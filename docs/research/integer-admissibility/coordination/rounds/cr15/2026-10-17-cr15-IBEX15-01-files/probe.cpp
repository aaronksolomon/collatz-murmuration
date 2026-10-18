// IBEX15/01 preregistered bounded five-singleton joint-scalar exact search.
#include <bits/stdc++.h>
using namespace std;
using i128=__int128_t;
static long long isqrtll(long long x) {
    if (x < 0) return -1;
    long long v=(long long) sqrtl((long double)x);
    while ((i128)(v+1)*(v+1)<=x) ++v;
    while ((i128)v*v>x) --v;
    return v;
}
int main(){
    constexpr long long LIMIT=4095;
    unsigned long long count=0, eligible=0, integral=0, squares=0, native=0, solutions=0;
    auto start=chrono::steady_clock::now();
    for(long long a=3;a<=LIMIT;a+=4) {
      if(a<=1||a%3==0) continue;
      for(long long b=a+4;b<=LIMIT;b+=4) {
        if(b%3==0) continue;
        for(long long e=9;e<=LIMIT;e+=8) {
          if(e%3==0) continue;
          ++count;
          long long s=2*(a+b)+7-e;
          if(s<=0) continue;
          i128 A=(i128)(3*a+1)*(3*b+1)*(3*e+1);
          i128 B=(i128)256*a*b*e-9*A;
          if(B<=0) continue;
          ++eligible;
          i128 numerator=(3*s+1)*A;
          if(numerator%B!=0) continue;
          ++integral;
          i128 p=numerator/B;
          if(p<=0 || p>LLONG_MAX) continue;
          i128 discr=(i128)s*s-4*p;
          if(discr<0 || discr>LLONG_MAX) continue;
          long long root=isqrtll((long long)discr);
          if((i128)root*root!=discr) continue;
          ++squares;
          if((s-root)%2) continue;
          long long c=(s-root)/2, d=(s+root)/2;
          if(!(1<c&&c<d&&d<=LIMIT && c%8==1&&d%8==1&&c%3&&d%3 && c!=e&&d!=e)) continue;
          ++native;
          i128 product=(i128)(3*a+1)*(3*b+1)*(3*c+1)*(3*d+1)*(3*e+1);
          i128 scaled=(i128)256*a*b*c*d*e;
          long long delta=(a+1)/2+(b+1)/2+(1-c)/4+(1-d)/4+(1-e)/4;
          if(product!=scaled || delta!=0){cerr<<"INCORRECT DERIVATION "<<a<<","<<b<<","<<c<<","<<d<<","<<e<<"\n";return 2;}
          ++solutions;
          cout<<"WITNESS a="<<a<<" b="<<b<<" c="<<c<<" d="<<d<<" e="<<e
              <<" starts="<<a+b+c+d+e<<" moment="<<delta<<"\n";
          if(solutions==10) goto end;
        }
      }
    }
    end:
    chrono::duration<double> elapsed=chrono::steady_clock::now()-start;
    cerr<<"LIMIT="<<LIMIT<<" trials="<<count<<" Bpositive="<<eligible<<" product_integer="<<integral
        <<" squares="<<squares<<" native="<<native<<" solutions="<<solutions<<" elapsed_seconds="<<elapsed.count()<<"\n";
}
