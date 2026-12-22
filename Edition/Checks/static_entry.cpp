// Independent signed entry histograms on a fixed twin grid.
// c++ -std=c++17 -pthread -O3 static_entry.cpp -o entry
// Arguments: z, upper prime cutoff, number of threads.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using u = uint32_t;
using wide = uint64_t;
struct Hist {
    wide pair=0, left=0, right=0;
};
int main(int argc, char **argv){
    assert(argc==4);
    u z=atoi(argv[1]), cut=atoi(argv[2]), workers=atoi(argv[3]);
    assert(43<=z && z<=131040 && cut<=250 && cut<z && workers>0 && workers<=10);
    u lo=(z+1)/6+1, hi=(wide(z)*z-1)/6;
    vector<u> ps;
    for(u q=5;q<=cut;q+=2){
        bool prime=true;
        for(u r=3;r*r<=q;r+=2)if(q%r==0)prime=false;
        if(prime) ps.push_back(q);
    }
    assert(!ps.empty());
    vector<vector<Hist>> sums(workers,vector<Hist>((cut+1)*(cut+1)));
    vector<thread> threads;
    constexpr u block=32768;
    constexpr wide left=1, right=1<<16, both=wide(1)<<32;
    for(u job=0;job<workers;++job)threads.emplace_back([&,job](){
        vector<wide> active(block), bucket(cut);
        for(u base=lo+block*job;base<=hi;base+=block*workers){
            u n=min(block,hi-base+1);
            fill_n(active.begin(),n,left+right+both);
            for(u q:ps){
                fill_n(bucket.begin(),q,0);
                // Sum consecutive turns. Three 16-bit counters do not interact.
                u t=0;
                for(;t+q<=n;t+=q)
                    for(u s=0;s<q;++s)bucket[s]+=active[t+s];
                for(u s=0;t+s<n;++s)bucket[s]+=active[t+s];
                for(u s=0;s<q;++s){
                    u k=(base+s)%q;
                    auto &h=sums[job][q*(cut+1)+k];
                    h.left+=bucket[s]&65535;
                    h.right+=(bucket[s]>>16)&65535;
                    h.pair+=bucket[s]>>32;
                }
                u inv=(q%6==1?5*q+1:q+1)/6;
                for(u s=(inv+q-base%q)%q;s<n;s+=q)active[s]&=right;
                for(u s=(2*q-inv-base%q)%q;s<n;s+=q)active[s]&=left;
            }
        }
    });
    for(auto& thread:threads)thread.join();
    printf("z,q,phase,F,E\n");
    for(u q:ps){
        vector<wide> F(q),E(q);
        for(auto& list:sums)for(u k=0;k<q;++k){
            const auto &h=list[q*(cut+1)+k];
            u a=(6*k+q-1)%q, b=(a+2)%q;
            F[a]+=h.pair; F[b]+=h.pair;
            E[a]+=h.left; E[b]+=h.right;
        }
        for(u a=0;a<q;++a)
            printf("%u,%u,%u,%llu,%llu\n",z,q,a,(unsigned long long)F[a],(unsigned long long)E[a]);
    }
}
