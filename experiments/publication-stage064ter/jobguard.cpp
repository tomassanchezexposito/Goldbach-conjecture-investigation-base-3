// Experimental Windows Job Object launcher. Not an authority or security sandbox.
// argv: memory MiB, active process limit, wall ms, absolute executable, args...
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <cstdio>
#include <string>
#include <vector>
#include <stdexcept>
#include <cwchar>
struct Handle {
 HANDLE h=nullptr;
 explicit Handle(HANDLE p=nullptr):h(p){}
 ~Handle(){if(h && h!=INVALID_HANDLE_VALUE)CloseHandle(h);}
 Handle(const Handle&)=delete; Handle& operator=(const Handle&)=delete;
};
static void req(bool ok,const char* msg){if(!ok)throw std::runtime_error(std::string(msg)+" winerr="+std::to_string(GetLastError()));}
static unsigned long long number(const wchar_t* s,unsigned long long max){
 if(!*s)throw std::runtime_error("empty number");
 unsigned long long n=0;
 for(;*s;++s){if(*s<L'0'||*s>L'9')throw std::runtime_error("bad number");auto d=static_cast<unsigned>(*s-L'0');if(n>(max-d)/10)throw std::runtime_error("overflow");n=n*10+d;}
 if(!n||n>max)throw std::runtime_error("limit range");return n;
}
static std::wstring quote(const std::wstring& s){
 std::wstring t=L"\"";size_t b=0;
 for(wchar_t c:s){if(c==L'\\'){++b;continue;}
 if(c==L'"')t.append(2*b+1,L'\\');else t.append(b,L'\\');
 b=0;t+=c;}t.append(2*b,L'\\');return t+L"\"";
}
struct Attributes{
 std::vector<unsigned char> data; LPPROC_THREAD_ATTRIBUTE_LIST p=nullptr;
 Attributes(){SIZE_T n=0;InitializeProcThreadAttributeList(nullptr,2,0,&n);req(n!=0,"attribute size");data.resize(n);p=reinterpret_cast<LPPROC_THREAD_ATTRIBUTE_LIST>(data.data());req(InitializeProcThreadAttributeList(p,2,0,&n)!=0,"attribute init");}
 ~Attributes(){DeleteProcThreadAttributeList(p);}
};
int wmain(int argc,wchar_t**argv){
 try{
 if(argc<5)throw std::runtime_error("usage: jobguard MiB tasks wall_ms exe args...");
 const auto memory=number(argv[1],65536)*1048576ULL;
 const auto tasks=static_cast<DWORD>(number(argv[2],1024));
 const auto wall=static_cast<DWORD>(number(argv[3],3600000));
 Handle job(CreateJobObjectW(nullptr,nullptr));req(job.h!=nullptr,"create job");
 JOBOBJECT_EXTENDED_LIMIT_INFORMATION lim{};
 lim.BasicLimitInformation.LimitFlags=JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE|JOB_OBJECT_LIMIT_JOB_MEMORY|JOB_OBJECT_LIMIT_ACTIVE_PROCESS;
 lim.BasicLimitInformation.ActiveProcessLimit=tasks;lim.JobMemoryLimit=static_cast<SIZE_T>(memory);
 req(SetInformationJobObject(job.h,JobObjectExtendedLimitInformation,&lim,sizeof(lim))!=0,"set limits");
 JOBOBJECT_EXTENDED_LIMIT_INFORMATION check{};
 req(QueryInformationJobObject(job.h,JobObjectExtendedLimitInformation,&check,sizeof(check),nullptr)!=0,"read back limits");
 req(check.JobMemoryLimit==memory&&check.BasicLimitInformation.ActiveProcessLimit==tasks&&(check.BasicLimitInformation.LimitFlags&lim.BasicLimitInformation.LimitFlags)==lim.BasicLimitInformation.LimitFlags,"limit readback mismatch");
 // Atomic job association during CreateProcess, not a post-start assignment race.
 // Explicit handle allowlist: job handle is not inherited.
 SECURITY_ATTRIBUTES sa{sizeof(sa),nullptr,TRUE};
 Handle in(CreateFileW(L"NUL",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,nullptr));
 req(in.h!=INVALID_HANDLE_VALUE,"open NUL");
 Handle out,err;
 req(DuplicateHandle(GetCurrentProcess(),GetStdHandle(STD_OUTPUT_HANDLE),GetCurrentProcess(),&out.h,0,TRUE,DUPLICATE_SAME_ACCESS)!=0,"stdout duplicate");
 req(DuplicateHandle(GetCurrentProcess(),GetStdHandle(STD_ERROR_HANDLE),GetCurrentProcess(),&err.h,0,TRUE,DUPLICATE_SAME_ACCESS)!=0,"stderr duplicate");
 HANDLE handles[]={in.h,out.h,err.h};HANDLE jobs[]={job.h};
 Attributes attr;
 req(UpdateProcThreadAttribute(attr.p,0,PROC_THREAD_ATTRIBUTE_HANDLE_LIST,handles,sizeof(handles),nullptr,nullptr)!=0,"handle list");
 req(UpdateProcThreadAttribute(attr.p,0,PROC_THREAD_ATTRIBUTE_JOB_LIST,jobs,sizeof(jobs),nullptr,nullptr)!=0,"job list");
 STARTUPINFOEXW si{};si.StartupInfo.cb=sizeof(si);si.StartupInfo.dwFlags=STARTF_USESTDHANDLES;
 si.StartupInfo.hStdInput=in.h;si.StartupInfo.hStdOutput=out.h;si.StartupInfo.hStdError=err.h;si.lpAttributeList=attr.p;
 std::wstring cmd;for(int i=4;i<argc;++i){if(i>4)cmd+=L" ";cmd+=quote(argv[i]);}
 PROCESS_INFORMATION pi{};
 req(CreateProcessW(argv[4],cmd.data(),nullptr,nullptr,TRUE,EXTENDED_STARTUPINFO_PRESENT|CREATE_SUSPENDED,nullptr,nullptr,&si.StartupInfo,&pi)!=0,"create in job");
 Handle process(pi.hProcess),thread(pi.hThread);
 BOOL member=FALSE;req(IsProcessInJob(process.h,job.h,&member)!=0&&member,"job membership");
 req(ResumeThread(thread.h)==1,"resume");
 DWORD waited=WaitForSingleObject(process.h,wall);
 if(waited==WAIT_TIMEOUT){req(TerminateJobObject(job.h,125)!=0,"terminate timeout");return 125;}
 req(waited==WAIT_OBJECT_0,"wait");
 DWORD code=0;req(GetExitCodeProcess(process.h,&code)!=0,"exit status");
 JOBOBJECT_BASIC_ACCOUNTING_INFORMATION acc{};
 req(QueryInformationJobObject(job.h,JobObjectBasicAccountingInformation,&acc,sizeof(acc),nullptr)!=0,"accounting");
 // A child must not outlive the leader. Fail even if the leader printed success.
 if(acc.ActiveProcesses!=0){req(TerminateJobObject(job.h,126)!=0,"terminate descendants");return 126;}
 req(QueryInformationJobObject(job.h,JobObjectExtendedLimitInformation,&lim,sizeof(lim),nullptr)!=0,"peak");
 std::fprintf(stderr,"JOB_PEAK_COMMIT=%llu\n",static_cast<unsigned long long>(lim.PeakJobMemoryUsed));
 // Do not collapse abnormal Windows status to a valid protocol status.
 return code<=4?static_cast<int>(code):127;
 }catch(const std::exception&e){std::fprintf(stderr,"JOB_UNAVAILABLE: %s\n",e.what());return 127;}
}
