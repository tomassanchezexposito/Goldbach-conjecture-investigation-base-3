#include <boost/multiprecision/cpp_int.hpp>
#include <iostream>
#include <vector>
#include <chrono>
#include <random>
#include <algorithm>
using boost::multiprecision::cpp_int;using I=cpp_int;
I root(const I& n){if(n==0)return 0;I x=1;x<<=(boost::multiprecision::msb(n)+2)/2;while(true){I y=(x+n/x)/2;if(y>=x)return x;x=y;}}
struct Out{I p=0,q=0;unsigned steps=0,roots=0;};
/* Known-pair split benchmark only. No primality certification, including the even path. */
Out solve(const I&M,bool filtered,unsigned cap){Out o;if(M<4||boost::multiprecision::msb(M)>255)return o;if((M&1)==0){o.p=2;o.q=M/2;return o;}I m=root(M);if(m*m<M)++m;I delta=m*m-M;unsigned mods[]={4,9,16,13};bool ok[4][16]={{}};for(unsigned i=0;i<4;i++){unsigned w=mods[i];bool sq[16]={};for(unsigned d=0;d<w;d++)sq[d*d%w]=1;unsigned r=(M%w).convert_to<unsigned>();for(unsigned a=0;a<w;a++)ok[i][a]=sq[(a*a%w+w-r)%w];}for(;o.steps<cap;++o.steps){bool yes=true;if(filtered)for(unsigned j=0;j<4;j++)if(!ok[j][(m%mods[j]).convert_to<unsigned>()]){yes=false;break;}if(yes){++o.roots;I d=root(delta);if(d*d==delta&&m-d>1){o.p=m-d;o.q=m+d;++o.steps;return o;}}delta+=2*m+1;++m;}return o;}
int main(int argc,char**argv){unsigned rounds=argc>1?std::stoul(argv[1]):5;if(!rounds||rounds>100)return 2;struct F{I m,p,q;unsigned k;};std::vector<F> fs;F f;while(std::cin>>f.m>>f.p>>f.q>>f.k){if(f.m<4||f.p<2||f.p>f.q||f.m!=f.p*f.q||boost::multiprecision::msb(f.m)>255||fs.size()>=10000)return 2;fs.push_back(f);}if(!std::cin.eof()||fs.empty())return 2;std::mt19937 g(112026);std::cout<<"round,filtered,wall_ns,found,limit,positions,roots\n";for(unsigned r=0;r<rounds;r++){unsigned first=g()%2;for(unsigned k=0;k<2;k++){bool fil=(first+k)%2;std::vector<Out> out;out.reserve(fs.size());auto t=std::chrono::steady_clock::now();for(auto& x:fs)out.push_back(solve(x.m,fil,20000));auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-t).count();unsigned found=0;uint64_t steps=0,roots=0;for(size_t i=0;i<fs.size();i++){auto& x=fs[i];auto& o=out[i];if((o.p!=0)!=(x.k<20000)||(o.p&&(o.p!=x.p||o.q!=x.q||o.steps!=x.k+1))||(!o.p&&o.steps!=20000))return 3;found+=o.p!=0;steps+=o.steps;roots+=o.roots;std::cerr<<r<<','<<fil<<','<<i<<','<<o.p<<','<<o.q<<','<<o.steps<<','<<o.roots<<'\n';}std::cout<<r<<','<<fil<<','<<ns<<','<<found<<','<<fs.size()-found<<','<<steps<<','<<roots<<'\n'<<std::flush;}}}
