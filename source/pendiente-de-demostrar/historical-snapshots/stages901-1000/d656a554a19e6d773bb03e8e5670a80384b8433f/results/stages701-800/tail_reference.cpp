// Trial division reference for the exact singular-factor ratio F(2m).
#include <cassert>
#include <iostream>
#include <cstdint>
int main(){
 for(int m=1;m<=100000;++m){int v=m;while(v%2==0)v/=2;int64_t a=1,b=1;
  for(int p=3;p<=v/p;p+=2)if(v%p==0){a*=p-1;b*=p-2;while(v%p==0)v/=p;}
  if(v>1){a*=v-1;b*=v-2;}
  assert(a<=m&&b<=m&&a>=b);
  std::cout<<m<<','<<a<<','<<b<<'\n';
 }
}
