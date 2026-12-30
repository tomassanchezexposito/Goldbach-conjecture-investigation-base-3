#define main reference_opt6_main
#include "reference_opt6.cpp"
#undef main
#include <thread>
#include <atomic>
#include <limits>
static bool validate_reference(const std::vector<U>& v,bool segmented){
 if(!std::is_sorted(v.begin(),v.end())||std::adjacent_find(v.begin(),v.end())!=v.end())return false;
 if(v.empty())return true;
 if(v.front()<2)return false;
 U lo=v.front(),hi=v.back(),s=root(hi);
 if(!segmented||hi-lo>4000000||s>1000000){for(U x:v)if(!prime64(x))return false;return true;}
 std::vector<bool> base(s+1,true), block(hi-lo+1,true);
 for(U p=2;p<=s;++p)if(base[p]){
  if(p<=s/p)for(U j=p*p;j<=s;j+=p)base[j]=false;
  U start=std::max(p*p,lo+(p-lo%p)%p);
  for(U j=start;j<=hi;j+=p)block[j-lo]=false;
 }
 for(U x:v)if(!block[x-lo])return false;
 return true;
}

static unsigned requested_workers=1; // Set only by the coordinating thread before construction.
static uint64_t validation_ns=0;
static bool validate_parallel(const std::vector<U>& v,bool segmented,unsigned workers){
 if(v.size()>1000000||workers==0||workers>20)throw std::runtime_error("invalid validator budget");
 if(workers==1)return validate_reference(v,segmented);
 if(!std::is_sorted(v.begin(),v.end())||std::adjacent_find(v.begin(),v.end())!=v.end())return false;
 if(v.empty())return true;
 if(v.front()<2)return false;
 if(segmented&&v.back()-v.front()<=4000000&&root(v.back())<=1000000)return validate_reference(v,segmented);
 std::atomic<bool> ok{true}; std::vector<std::thread> ts;ts.reserve(workers);
 try {for(unsigned k=0;k<workers;++k)ts.emplace_back([&,k]{for(size_t i=v.size()*k/workers;i<v.size()*(k+1)/workers;++i)if(!prime64(v[i])){ok.store(false);break;}});}catch(...){for(auto& t:ts)t.join();throw;}
 for(auto& t:ts)t.join();return ok.load();
}
static bool validate(const std::vector<U>& v,bool segmented){
 auto t=std::chrono::steady_clock::now();bool ok=validate_parallel(v,segmented,requested_workers);validation_ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-t).count();return ok;
}
static const std::array<unsigned,7> WORKERS={1,2,4,8,12,16,20};
static unsigned choose_workers(const std::vector<U>& v){if(v.empty()||v.size()<4096||(v.back()-v.front()<=4000000&&root(v.back())<=1000000))return 1;return std::min(20u,std::max(1u,std::thread::hardware_concurrency()));}
static void regress(){
 std::mt19937_64 g(9001);unsigned n=0;
 for(U b:{2ULL,2147483648ULL,1099511627776ULL,9223372036854775808ULL})for(unsigned k=0;k<20;++k){
  std::vector<U> v;for(unsigned i=0;i<32;++i){U x=b+g()%10000000;unsigned j=0;while(!prime64(x)&&j++<10000)++x;if(!prime64(x))throw std::runtime_error("prime fixture budget");v.push_back(x);}std::sort(v.begin(),v.end());v.erase(std::unique(v.begin(),v.end()),v.end());
  for(int bad=0;bad<2;++bad){if(bad){auto i=v.size()/2;v[i]=v[i]+1;std::sort(v.begin(),v.end());}bool want=validate_reference(v,false);if(want!=!bad)throw std::runtime_error("fixture invalid");for(unsigned w:WORKERS){if(validate_parallel(v,true,w)!=want)throw std::runtime_error("validation mismatch");++n;}}
 }
 for(auto v:{std::vector<U>{},std::vector<U>{2},std::vector<U>{1},std::vector<U>{2,2},std::vector<U>{5,3},std::vector<U>{3,9,9223372036854775783ULL},std::vector<U>{3,5,UINT64_MAX},std::vector<U>{2,3,5,7,11}})for(unsigned w:WORKERS){if(validate_parallel(v,true,w)!=validate_reference(v,false))throw std::runtime_error("edge");++n;}
 unsigned selector_checks=0;
 for(auto v:{std::vector<U>{},std::vector<U>{2,3,5},std::vector<U>{3,9},std::vector<U>{3,9223372036854775783ULL}}){unsigned w=choose_workers(v);if(w<1||w>20||validate_parallel(v,true,w)!=validate_reference(v,false))throw std::runtime_error("selector mismatch");++selector_checks;}
 std::cout<<"selector_checks="<<selector_checks<<'\n';
 // Independently enumerate the partition for small lengths and all worker counts.
 unsigned partitions=0;for(size_t sz=0;sz<=1024;++sz)for(unsigned w:WORKERS){std::vector<unsigned> seen(sz);for(unsigned k=0;k<w;++k)for(size_t i=sz*k/w;i<sz*(k+1)/w;++i)++seen[i];for(auto x:seen)if(x!=1)throw std::runtime_error("partition");++partitions;}
 std::cout<<"validation_checks="<<n<<" partition_cases="<<partitions<<'\n';
}
int opt10_list_benchmark_main(int argc,char**argv){try{
 if(argc>1&&std::string(argv[1])=="regress"){regress();return 0;}
 unsigned count,n; if(!(std::cin>>count>>n)||count>1000000||n>1000000)throw std::runtime_error("input");std::vector<U> v(count);for(auto& x:v)if(!(std::cin>>x))throw std::runtime_error("input values");
 std::vector<Fixture> fs(n);for(auto& f:fs){std::cin>>f.M>>f.p>>f.q>>f.expected;if(!std::cin||(W)f.p*f.q!=f.M||!prime64(f.p)||!prime64(f.q))throw std::runtime_error("fixture");if(f.expected!=(std::binary_search(v.begin(),v.end(),f.p)&&std::binary_search(v.begin(),v.end(),f.q)))throw std::runtime_error("fixture label");}
 unsigned rounds=argc>1?std::stoul(argv[1]):40; if(rounds==0||rounds>1000)throw std::runtime_error("round limit");
 std::array<unsigned,8> order{1,2,4,8,12,16,20,0};std::mt19937 g(901);if(!validate_reference(v,false))throw std::runtime_error("fixture invalid");
 const bool fallback=!v.empty()&&(v.back()-v.front()>4000000||root(v.back())>1000000);
 std::cerr<<"validation_route="<<(fallback?"individual":"segmented")<<'\n';
 std::cout<<"round,workers,actual_workers,validation_ns,prep_ns,search_ns,total_ns,cpu_ns,found,no_pair,limit,work\n";
 std::vector<Out> expected(n);bool ready=false;
 for(unsigned r=0;r<rounds;++r){std::shuffle(order.begin(),order.end(),g);for(unsigned w:order){std::vector<Out> out(n);requested_workers=w?w:choose_workers(v);auto c=std::clock();auto t=std::chrono::steady_clock::now();List L(v,true);auto p=std::chrono::steady_clock::now();for(unsigned i=0;i<n;++i)out[i]=solve(8,fs[i].M,L,BUDGET);auto e=std::chrono::steady_clock::now();auto ec=std::clock();auto ns=[](auto d){return std::chrono::duration_cast<std::chrono::nanoseconds>(d).count();};unsigned found=0,no=0,lim=0;U work=0;
 for(unsigned i=0;i<n;++i){verify(out[i],fs[i]);if(ready&&(out[i].status!=expected[i].status||out[i].p!=expected[i].p||out[i].q!=expected[i].q||out[i].work!=expected[i].work))throw std::runtime_error("output mismatch");found+=out[i].status==1;no+=out[i].status==0;lim+=out[i].status==2;work+=out[i].work;std::cerr<<r<<','<<w<<','<<i<<','<<out[i].status<<','<<out[i].p<<','<<out[i].q<<','<<out[i].work<<'\n';}if(!ready){expected=out;ready=true;}
 std::cout<<r<<','<<w<<','<<requested_workers<<','<<validation_ns<<','<<ns(p-t)<<','<<ns(e-p)<<','<<ns(e-t)<<','<<U((ec-c)*1e9/CLOCKS_PER_SEC)<<','<<found<<','<<no<<','<<lim<<','<<work<<'\n'<<std::flush;}}
 return 0;}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
