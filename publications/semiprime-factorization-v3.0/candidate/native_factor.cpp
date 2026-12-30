#define Out FactorOut
#define root factor_root
#define main opt10_factor_benchmark_main
#include "factor10.cpp"
#undef main
#include "api.hpp"
static Answer classify(U M,Out o){if(!o.p)return {4,0,0,o.midpoints,o.evals};if(o.p<2||o.p>o.q||o.q!=M/o.p||M%o.p)throw std::runtime_error("factor product mismatch");if(!prime64(o.p)||!prime64(o.q))return {3,0,0,o.midpoints,o.evals};return {1,o.p,o.q,o.midpoints,o.evals};}
Answer native_factor(U64 M,unsigned mode){if(M<4)return {0,0,0,0,0};if(prime64(M))return {2,0,0,0,0};if(!(M&1)){Out o;accept(o,M,2);return classify(M,o);}if(mode==1)return classify(M,rho(M,true));if(mode==2){auto r=solve64(M,420,MID_CAP,1,1);return {r.status,r.p,r.q,r.tested,0};}if(mode!=0)throw std::runtime_error("unsupported mode");Out a=fermat(M,8);if(a.p)return classify(M,a);auto h=solve64(M,420,32,1,1);if(h.status!=4)return {h.status,h.p,h.q,a.midpoints+h.tested,0};auto b=rho(M,true);b.midpoints=a.midpoints+h.tested;return classify(M,b);}
