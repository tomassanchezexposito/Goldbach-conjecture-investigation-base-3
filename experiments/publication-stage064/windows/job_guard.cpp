// Trusted Windows process-tree envelope. Does not interpret PRMC.
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#define _WIN32_WINNT 0x0A00
#include <windows.h>
#include <string>
#include <vector>
#include <iostream>
#include <stdexcept>
#include <cwchar>
struct H {
 HANDLE h=nullptr;
 explicit H(HANDLE v=nullptr):h(v){}
 ~H(){if(h&&h!=INVALID_HANDLE_VALUE)CloseHandle(h);}
 H(const H&)=delete; H& operator=(const H&)=delete;
};
void req(bool c,const char* s){if(!c)throw std::runtime_error(std::string(s)+" error "+std::to_string(GetLastError()));}
unsigned long long num(const wchar_t* s,unsigned long long max){
 std::wstring x(s);req(!x.empty()&&x.find_first_not_of(L"0123456789")==std::wstring::npos,"number");
 auto v=std::stoull(x);req(v>0&&v<=max,"range");return v;
}
std::wstring quote(const std::wstring& s){
 std::wstring out=L"\"";size_t b=0;
 for(wchar_t c:s){if(c==L'\\'){++b;continue;}
  if(c==L'"')out.append(2*b+1,L'\\');else out.append(b,L'\\');
  b=0;out+=c;
 }out.append(2*b,L'\\');return out+L"\"";
}
struct Attr {
 std::vector<unsigned char> data;LPPROC_THREAD_ATTRIBUTE_LIST p=nullptr;
 Attr(){SIZE_T n=0;InitializeProcThreadAttributeList(nullptr,1,0,&n);req(n>0,"attribute size");
 data.resize(n);p=reinterpret_cast<LPPROC_THREAD_ATTRIBUTE_LIST>(data.data());
 req(InitializeProcThreadAttributeList(p,1,0,&n)!=0,"attributes");}
 ~Attr(){if(p)DeleteProcThreadAttributeList(p);}
};
int wmain(int argc,wchar_t**argv){
 try{
  req(argc>=5,"usage: job_guard MEMORY_BYTES WALL_MS TASKS EXE [ARGS]");
  auto mem=num(argv[1],1ULL<<40),wall=num(argv[2],3600000),tasks=num(argv[3],4096);
  H job(CreateJobObjectW(nullptr,nullptr));req(job.h!=nullptr,"create job");
  JOBOBJECT_EXTENDED_LIMIT_INFORMATION lim{};
  lim.BasicLimitInformation.LimitFlags=JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE|JOB_OBJECT_LIMIT_JOB_MEMORY|JOB_OBJECT_LIMIT_ACTIVE_PROCESS;
  lim.BasicLimitInformation.ActiveProcessLimit=static_cast<DWORD>(tasks);lim.JobMemoryLimit=static_cast<SIZE_T>(mem);
  req(SetInformationJobObject(job.h,JobObjectExtendedLimitInformation,&lim,sizeof(lim))!=0,"set limits");
  JOBOBJECT_EXTENDED_LIMIT_INFORMATION check{};
  req(QueryInformationJobObject(job.h,JobObjectExtendedLimitInformation,&check,sizeof(check),nullptr)!=0,"read limits");
  req(check.JobMemoryLimit==mem&&check.BasicLimitInformation.ActiveProcessLimit==tasks&&
   (check.BasicLimitInformation.LimitFlags&lim.BasicLimitInformation.LimitFlags)==lim.BasicLimitInformation.LimitFlags,"verify limits");
  // Atomic assignment at creation; no uncontained running child. No breakaway flag.
  Attr attr;HANDLE list[]={job.h};
  req(UpdateProcThreadAttribute(attr.p,0,PROC_THREAD_ATTRIBUTE_JOB_LIST,list,sizeof(list),nullptr,nullptr)!=0,"job attribute");
  STARTUPINFOEXW si{};si.StartupInfo.cb=sizeof(si);si.lpAttributeList=attr.p;
  si.StartupInfo.dwFlags=STARTF_USESTDHANDLES;
  si.StartupInfo.hStdInput=GetStdHandle(STD_INPUT_HANDLE);
  si.StartupInfo.hStdOutput=GetStdHandle(STD_OUTPUT_HANDLE);
  si.StartupInfo.hStdError=GetStdHandle(STD_ERROR_HANDLE);
  std::wstring line;
  for(int i=4;i<argc;++i){if(i>4)line+=L' ';line+=quote(argv[i]);}
  PROCESS_INFORMATION pi{};
  req(CreateProcessW(argv[4],line.data(),nullptr,nullptr,TRUE,EXTENDED_STARTUPINFO_PRESENT,nullptr,nullptr,&si.StartupInfo,&pi)!=0,"create in job");
  H process(pi.hProcess),thread(pi.hThread);
  BOOL in=FALSE;req(IsProcessInJob(process.h,job.h,&in)!=0&&in,"membership");
  std::cerr<<"PRMC_JOB_READY\n";
  DWORD wait=WaitForSingleObject(process.h,static_cast<DWORD>(wall));
  if(wait==WAIT_TIMEOUT){TerminateJobObject(job.h,3);std::cerr<<"ResourceLimit: wall\n";return 3;}
  req(wait==WAIT_OBJECT_0,"wait");
  DWORD code=0;req(GetExitCodeProcess(process.h,&code)!=0,"exit");
  JOBOBJECT_BASIC_ACCOUNTING_INFORMATION acc{};
  req(QueryInformationJobObject(job.h,JobObjectBasicAccountingInformation,&acc,sizeof(acc),nullptr)!=0,"accounting");
  if(acc.ActiveProcesses!=0){TerminateJobObject(job.h,4);std::cerr<<"Unavailable: descendants outlived root\n";return 4;}
  req(QueryInformationJobObject(job.h,JobObjectExtendedLimitInformation,&check,sizeof(check),nullptr)!=0,"peak");
  std::cerr<<"PRMC_JOB_PEAK_COMMIT "<<check.PeakJobMemoryUsed<<"\n";
  if(code==0||code==2||code==3||code==4)return static_cast<int>(code);
  std::cerr<<"Unavailable: child exit "<<code<<"\n";return 4;
 }catch(const std::exception&e){std::cerr<<"Unavailable: "<<e.what()<<"\n";return 4;}
}
