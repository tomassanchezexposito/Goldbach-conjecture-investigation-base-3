// Compare resident compressed data structures, not decoded integer vectors.
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <sys/resource.h>
#include <roaring/roaring.h>
#include <sdsl/sd_vector.hpp>
#include <primesieve.hpp>
using U=uint32_t;using L=uint64_t;using V=std::vector<U>;using C=std::chrono::steady_clock;
double us(C::time_point t){return std::chrono::duration<double,std::micro>(C::now()-t).count();}
std::vector<L> odd_sieve(L lo,L hi){
  L root=std::sqrt((long double)hi);while((root+1)<=hi/(root+1))++root;while(root>hi/root)--root;
  std::vector<bool> a(root+1,true);a[0]=false;if(root)a[1]=false;
  for(L p=2;p<=root/p;++p)if(a[p])for(L j=p*p;j<=root;j+=p)a[j]=false;
  std::vector<L> primes,out;for(L p=3;p<=root;p+=2)if(a[p])primes.push_back(p);
  if(lo<=2&&hi>=2)out.push_back(2);
  L l=std::max<L>(3,lo|1), block=1<<20;
  while(l<=hi){
    L m=std::min(block,(hi-l)/2+1),h=l+2*(m-1);
    std::vector<uint8_t> b(m,1);
    for(L p:primes){if(p>h/p)break;L s=std::max(p*p,((l+p-1)/p)*p);if(!(s&1))s+=p;if(s<=h)for(L i=(s-l)/2;i<m;i+=p)b[i]=0;}
    for(L i=0;i<m;++i)if(b[i])out.push_back(l+2*i);
    l=h+2;
  }
  return out;
}
int main(int argc,char** argv){
 if(argc==6&&std::string(argv[1])=="sieve"){
  std::string mode=argv[2];L lo=std::stoull(argv[3]),hi=std::stoull(argv[4]);auto t=C::now();std::vector<L> v;
  if(mode=="odd")v=odd_sieve(lo,hi);else if(mode=="primesieve"){primesieve::set_num_threads(1);primesieve::generate_primes(lo,hi,&v);}else return 2;
  auto elapsed=us(t);struct rusage ru;getrusage(RUSAGE_SELF,&ru);
  std::ofstream f(argv[5],std::ios::binary);f.write((const char*)v.data(),v.size()*8);if(!f)return 3;
  std::cout<<mode<<","<<lo<<","<<hi<<","<<v.size()<<","<<elapsed/1000<<","<<ru.ru_maxrss<<",PASS\n";return 0;
 }
 if(argc!=5)return 2;
 std::ifstream f(argv[1],std::ios::binary|std::ios::ate);auto n=f.tellg();if(n<=0||n%4)return 3;V orig(size_t(n)/4);f.seekg(0);f.read((char*)orig.data(),n);
 U W=std::stoul(argv[2]);std::string method=argv[3];V R,rank(W,UINT32_MAX),ex,a;
 for(U r=0;r<W;++r)if(std::gcd(r,W)==1){rank[r]=R.size();R.push_back(r);}
 for(U x:orig){if(rank[x%W]==UINT32_MAX)ex.push_back(x);else a.push_back((x/W)*R.size()+rank[x%W]);}
 if(a.empty())return 4;U anchor=a.front();for(auto& x:a)x-=anchor;L span=L(a.back())+1;
 roaring_bitmap_t* rb=nullptr;sdsl::sd_vector<> ef;std::string payload;auto t=C::now();
 if(method=="roaring"){
  rb=roaring_bitmap_of_ptr(a.size(),a.data());roaring_bitmap_run_optimize(rb);payload.resize(roaring_bitmap_portable_size_in_bytes(rb));roaring_bitmap_portable_serialize(rb,payload.data());roaring_bitmap_free(rb);rb=roaring_bitmap_portable_deserialize_safe(payload.data(),payload.size());if(!rb)return 5;
 }else if(method=="ef"){
  sdsl::sd_vector_builder builder(span,a.size());for(auto u:a)builder.set(u);sdsl::sd_vector<> v(builder);std::ostringstream s(std::ios::binary|std::ios::out);v.serialize(s);payload=s.str();std::istringstream in(payload,std::ios::binary|std::ios::in);ef.load(in);
 }else return 2;
 double build=us(t)/1000;sdsl::sd_vector<>::rank_1_type er(&ef);sdsl::sd_vector<>::select_1_type es(&ef);
 auto rankregular=[&](L x)->L{L u=(x/W)*R.size()+(std::lower_bound(R.begin(),R.end(),x%W)-R.begin());if(u<=anchor)return 0;u-=anchor;if(u>=span)return a.size();return rb?roaring_bitmap_rank(rb,U(u-1)):er(u);};
 auto contains=[&](L x)->bool{U j=rank[x%W];if(j==UINT32_MAX)return std::binary_search(ex.begin(),ex.end(),x);L u=(x/W)*R.size()+j;if(u<anchor||u-anchor>=span)return false;u-=anchor;return rb?roaring_bitmap_contains(rb,U(u)):ef[u];};
 auto rankall=[&](L x)->L{return rankregular(x)+(std::lower_bound(ex.begin(),ex.end(),x)-ex.begin());};
 auto select=[&](L k)->L{L lo=0,hi=ex.size();while(lo<hi){L i=(lo+hi)/2,pos=rankregular(ex[i])+i;if(pos==k)return ex[i];if(pos<k)lo=i+1;else hi=i;}U u=0;if(rb){if(!roaring_bitmap_select(rb,U(k-lo),&u))throw std::runtime_error("select");}else u=es(k-lo+1);L abs=L(u)+anchor;return abs/R.size()*W+R[abs%R.size()];};
 std::ifstream q(argv[4]);L p,y,r,k;std::vector<double> times[4];while(q>>p>>y>>r>>k){auto z=C::now();bool c=contains(p);times[0].push_back(us(z));if(!c)return 6;z=C::now();c=contains(y);times[1].push_back(us(z));if(c)return 7;z=C::now();L rr=rankall(y);times[2].push_back(us(z));if(rr!=r)return 8;z=C::now();L v=select(k);times[3].push_back(us(z));if(v!=p)return 9;}
 if(times[0].size()!=1000)return 10;
 struct rusage ru;getrusage(RUSAGE_SELF,&ru);
 std::cout<<argv[1]<<","<<method<<","<<W<<","<<payload.size()<<","<<build<<","<<ru.ru_maxrss;
 for(auto& v:times){std::sort(v.begin(),v.end());std::cout<<","<<v[500]<<","<<v[990];}std::cout<<",PASS\n";
 if(rb)roaring_bitmap_free(rb);
}
