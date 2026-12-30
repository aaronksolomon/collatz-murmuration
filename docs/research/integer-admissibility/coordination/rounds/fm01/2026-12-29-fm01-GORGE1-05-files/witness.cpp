// GORGE1/05 F. Shortcut 3, first visit at equal weight to signed difference -1.
// u,v = cumulative weights. g=v-u. z=3^(-g)_+ y - 3^(g)_+ x, NOT reduced modulo a period.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <sys/resource.h>
using namespace std;
using I=long long;
constexpr int H=10,A=32768;
constexpr I unit=1LL<<40, one=20*unit, outside=11*unit;
using Grid=I[2*H+1][2*A+1];
static Grid X,Y;
int three[H+2]={1};

// Orient the heavier clock second. At ties with opposite bits put the odd one second.
// Signs convert the result back to the original order of the two trajectories.
I follow(const Grid &a,int g,int z,int e){
    int f=e^(abs(z)%2),sign=1;
    if(g<0 || (g==0 && f<e)){
        g=-g; z=-z; sign=-1; swap(e,f);
    }
    int h=g+f-e;
    assert(h>=0 && h<=H+1);
    int numerator=(f?3*z+1:z)-three[h]*e;
    assert(numerator%2==0);
    int t=numerator/2;
    if(h>H || abs(t)>A)return outside;
    return a[H+sign*h][A+sign*t];
}
I value(const Grid &a,int g,int z){
    return (follow(a,g,z,0)+follow(a,g,z,1))/2;
}
int main(){
    auto start=chrono::steady_clock::now();
    for(int h=1;h<=H+1;h++)three[h]=three[h-1]*3;
    Grid *a=&X,*b=&Y;
    (*a)[H][A-1]=one;
    for(int n=1;n<=1200;n++){
        for(int g=-H;g<=H;g++)for(int z=-A;z<=A;z++){
            I t=value(*a,g,z);
            if(g==0 && z==0)t=0;
            if(g==0 && z==-1)t=one;
            assert(t>=(*a)[H+g][A+z] && t<=one);
            (*b)[H+g][A+z]=t;
        }
        swap(a,b);
        auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-start).count();
        if(ms>300000)return 2;
        if(n%300==0){
            struct rusage u;getrusage(RUSAGE_SELF,&u);
            cerr<<n<<" ms "<<ms<<" rss "<<u.ru_maxrss<<endl;
        }
    }
    I every=one,filtered=one;
    for(int g=-8;g<=8;g++)for(int z=-8192;z<=8192;z++){
        if(abs(g)<8 && 2*abs(z)+three[abs(g)]<=8192)continue;
        I t=(*a)[H+g][A+z];
        every=min(every,t);
        if(g==0 || z%3!=0)filtered=min(filtered,t);
    }
    // One positive step, then the 1200-step lower array, including immediate stops.
    I r=value(*a,0,1),R=value(*a,0,-1);
    cout<<"one "<<one<<"\nexit "<<outside<<"\nall "<<every<<"\nfiltered "<<filtered
        <<"\nr "<<r<<"\nR "<<R<<"\nr+R-one "<<r+R-one<<'\n';
    if(filtered<outside || r+R<=one)return 1;
}
