#pragma once
#include <cstdint>
using U64=std::uint64_t;
struct Answer {unsigned status; U64 p,q,midpoints,evals; U64 list_work=0;};
// 0 invalid, 1 prime pair, 2 prime, 3 not semiprime, 4 inconclusive, 5 no admissible list pair.
Answer native_factor(U64 M,unsigned mode=0);
