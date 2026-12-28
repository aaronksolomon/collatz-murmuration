#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using I=long;
using Z=mpz_class;
struct C{Z a,b;};
C prod(C x,C y){return {x.a*y.a-2*x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};}
C power(C x,I n){
    C y{1,0};
    while(n){
        if(n%2)y=prod(y,x);
        n/=2;if(n)x=prod(x,x);
    }
    return y;
}
Z count(I n,I u){
    vector<I> d{1};
    I g=gcd(n,u);
    for(I k=2;k<=g;k++){
        if(k*k>g)k=g;
        if(g%k==0){
            I nold=d.size();
            for(int j=0;j<nold;j++)d.push_back(-k*d[j]);
            while(g%k==0)g/=k;
        }
    }
    Z t=0;
    for(auto j:d){
        Z b;mpz_bin_uiui(b.get_mpz_t(),n/abs(j),u/abs(j));
        if(j>0)t+=b;else t-=b;
    }
    assert(t%n==0);return t/n;
}
int main(){
    string line;
    set<string> done;
    cout<<"map,n,u,Pbits,Dbits,E_floor_scaled_1e12\n";
    while(getline(cin,line)){
        replace(line.begin(),line.end(),',',' ');
        string s;I id,a,b,h,n,u;
        istringstream in(line);
        if(!(in>>s>>id>>a>>b>>h>>n>>u)||!u)continue;
        string k=s+","+to_string(n)+","+to_string(u);
        if(!done.insert(k).second)continue;
        if(n==1504&&u==752){cout<<k<<",,,8745419402502"<<endl;continue;} // GCR2 and GCR3
        Z P=count(n,u);
        C x=power({0,1},n);
        if(s[0]=='m'&&n%2){x.a=-x.a;x.b=-x.b;}
        C y=power(s=="lo"?C{1,-1}:s=="hi"?C{-1,2}:s[1]=='p'?C{-1,-1}:C{1,1},u);
        Z w=x.a-y.a,v=x.b-y.b,d=w*w+w*v+2*v*v;
        assert(P>0&&d>0);
        cout<<k<<","<<mpz_sizeinbase(P.get_mpz_t(),2)<<","<<mpz_sizeinbase(d.get_mpz_t(),2)<<","<<(P*1000000000000L)/d<<endl;
    }
}
