// Stage 04: native official-codec benchmark candidate, not a PRMC implementation.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <string>
#include <vector>
#include <sys/resource.h>
#include <roaring/roaring.h>
#include <sdsl/sd_vector.hpp>
#include <zstd.h>
#include <primesieve.hpp>
#include "codecfactory.h"
using V=std::vector<uint32_t>;
using Clock=std::chrono::steady_clock;
double ms(Clock::time_point t){return std::chrono::duration<double,std::milli>(Clock::now()-t).count();}
void save(const std::string& path,const V& v){std::ofstream f(path,std::ios::binary);f.write((const char*)v.data(),v.size()*4);if(!f)throw std::runtime_error("write");}
V load(const std::string& path){std::ifstream f(path,std::ios::binary|std::ios::ate);auto n=f.tellg();if(n<0||n%4)throw std::runtime_error("read");V v(size_t(n)/4);f.seekg(0);f.read((char*)v.data(),n);if(!f||v.empty()||!std::is_sorted(v.begin(),v.end())||std::adjacent_find(v.begin(),v.end())!=v.end())throw std::runtime_error("bad input");return v;}
int main(int argc,char** argv){
 if(argc==3 && std::string(argv[1])=="generate"){
   std::string d=argv[2];V v;auto t=Clock::now();
   if(d=="1m"||d=="2m"||d=="10m")primesieve::generate_n_primes(d=="1m"?1000000:d=="2m"?2000000:10000000,11,&v);
   else if(d=="shift")primesieve::generate_primes(1000000000,1010000000,&v);
   else if(d=="uniform"){std::mt19937 g(17);v.resize(1000000);for(auto& x:v)x=g()%32452920;std::sort(v.begin(),v.end());v.erase(std::unique(v.begin(),v.end()),v.end());}
   else return 2;
   std::cout<<"generate,"<<d<<","<<v.size()<<","<<ms(t)<<"\n";save(d+".u32",v);return 0;
 }
 if(argc!=4)return 2;
 auto input=load(argv[1]);std::string mode=argv[2];uint32_t W=std::stoul(argv[3]);
 auto t=Clock::now();V residues,rank(W,UINT32_MAX),ex,a;
 for(uint32_t r=0;r<W;++r)if(std::gcd(r,W)==1){rank[r]=residues.size();residues.push_back(r);}
 for(auto x:input){if(rank[x%W]==UINT32_MAX)ex.push_back(x);else a.push_back((x/W)*residues.size()+rank[x%W]);}
 if(a.empty())return 3;uint32_t anchor=a.front();for(auto& x:a)x-=anchor;
 double project=ms(t);t=Clock::now();std::string bytes;V out(a.size());
 if(mode=="roaring"){
   auto* r=roaring_bitmap_of_ptr(a.size(),a.data());roaring_bitmap_run_optimize(r);
   bytes.resize(roaring_bitmap_portable_size_in_bytes(r));roaring_bitmap_portable_serialize(r,bytes.data());roaring_bitmap_free(r);
 }else if(mode=="ef"){
   sdsl::sd_vector_builder b(uint64_t(a.back())+1,a.size());for(auto x:a)b.set(x);sdsl::sd_vector<> v(b);std::ostringstream s(std::ios::binary|std::ios::out);v.serialize(s);bytes=s.str();
 }else if(mode=="fastpfor"||mode=="zstd3"||mode=="zstd9"){
   V gaps=a;for(size_t i=gaps.size()-1;i>0;--i)gaps[i]-=gaps[i-1];
   if(mode=="fastpfor"){FastPForLib::CODECFactory f;auto c=f.getFromName("simdfastpfor256");V buf(2*gaps.size()+1024);size_t n=buf.size();c->encodeArray(gaps.data(),gaps.size(),buf.data(),n);bytes.assign((char*)buf.data(),n*4);}
   else{bytes.resize(ZSTD_compressBound(gaps.size()*4));auto n=ZSTD_compress(bytes.data(),bytes.size(),gaps.data(),gaps.size()*4,mode=="zstd3"?3:9);if(ZSTD_isError(n))return 4;bytes.resize(n);}
 }else return 2;
 double enc=ms(t);t=Clock::now();
 if(mode=="roaring"){auto* r=roaring_bitmap_portable_deserialize_safe(bytes.data(),bytes.size());if(!r||roaring_bitmap_get_cardinality(r)!=a.size())return 5;roaring_bitmap_to_uint32_array(r,out.data());roaring_bitmap_free(r);}
 else if(mode=="ef"){std::istringstream s(bytes,std::ios::binary|std::ios::in);sdsl::sd_vector<> v;v.load(s);sdsl::sd_vector<>::select_1_type sel(&v);for(size_t i=0;i<out.size();++i)out[i]=sel(i+1);}
 else if(mode=="fastpfor"){FastPForLib::CODECFactory f;auto c=f.getFromName("simdfastpfor256");V words(bytes.size()/4);memcpy(words.data(),bytes.data(),bytes.size());size_t n=out.size();c->decodeArray(words.data(),words.size(),out.data(),n);if(n!=out.size())return 6;std::partial_sum(out.begin(),out.end(),out.begin());}
 else{auto n=ZSTD_decompress(out.data(),out.size()*4,bytes.data(),bytes.size());if(n!=out.size()*4)return 7;std::partial_sum(out.begin(),out.end(),out.begin());}
 if(out!=a)return 8;for(auto& x:out){x+=anchor;x=(x/residues.size())*W+residues[x%residues.size()];}
 out.insert(out.end(),ex.begin(),ex.end());std::sort(out.begin(),out.end());if(out!=input)return 9;
 double dec=ms(t);std::mt19937 rng(31);std::vector<double> pos,neg;for(int i=0;i<1000;++i){auto x=input[rng()%input.size()];auto z=Clock::now();bool ok=std::binary_search(out.begin(),out.end(),x);pos.push_back(ms(z)*1000);if(!ok)return 10;uint32_t y=x;do{++y;}while(std::binary_search(input.begin(),input.end(),y));z=Clock::now();ok=std::binary_search(out.begin(),out.end(),y);neg.push_back(ms(z)*1000);if(ok)return 11;}
 std::sort(pos.begin(),pos.end());std::sort(neg.begin(),neg.end());struct rusage ru;getrusage(RUSAGE_SELF,&ru);
 // Accounting convention: 64-byte common wrapper allowance + 4 bytes per exception; not a serialized wrapper.
 std::cout<<argv[1]<<","<<mode<<","<<W<<","<<input.size()<<","<<bytes.size()<<","<<ex.size()<<","<<bytes.size()+64+4*ex.size()<<","<<project<<","<<enc<<","<<dec<<","<<pos[500]<<","<<pos[990]<<","<<neg[500]<<","<<neg[990]<<","<<ru.ru_maxrss<<",PASS\n";
}
