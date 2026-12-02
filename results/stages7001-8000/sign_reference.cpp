#include <iostream>
#include <vector>
#include <utility>
using namespace std;
using Edge=pair<int,int>;
// Enumerate every matching and every compatible Boolean sign vector.
void visit(int n,int free,vector<Edge>& e){
    if(free){
        int a=__builtin_ctz(static_cast<unsigned>(free));
        int rest=free^(1<<a);
        visit(n,rest,e);
        for(int b=a+1;b<n;++b)if(rest&(1<<b)){
            e.emplace_back(a,b); visit(n,rest^(1<<b),e); e.pop_back();
        }
        return;
    }
    int size=1<<n, allowed=0;
    vector<int> sums(size);
    for(int signs=0;signs<size;++signs){
        bool ok=true;
        for(auto [a,b]:e)if(((signs>>a)&1)==((signs>>b)&1)){ok=false;break;}
        if(!ok)continue;
        ++allowed;
        for(int m=0;m<size;++m){
            sums[m]+=(__builtin_popcount(static_cast<unsigned>(signs&m))%2)?-1:1;
        }
    }
    cout<<n<<' '<<e.size();for(auto [a,b]:e)cout<<' '<<a<<' '<<b;
    cout<<' '<<allowed;for(int s:sums)cout<<' '<<s;cout<<'\n';
}
int main(){for(int n=0;n<=7;++n){vector<Edge> e;visit(n,(1<<n)-1,e);}}
