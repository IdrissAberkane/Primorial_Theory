// Independent departures and paired maxima on the fixed twin grid.
// Build with c++ -std=c++17 -O3 -pthread. Usage: ./counts Z THREADS > table.csv
// Append increasing right cutoffs, ending at Z, for a frozen entry scan instead.
#include <algorithm>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <utility>
#include <vector>
using namespace std;
using u = uint32_t;
using wide = uint64_t;
struct Record {
    u before=0, peak=0;
    vector<pair<u,u>> ties; // residue, terminal count
};
vector<u> primes(u z) {
    vector<bool> seen(z+1);
    vector<u> ps;
    for(u i=2;i<=z;++i) if(!seen[i]){
        if (i>=5) ps.push_back(i);
        for(u j=i+i;j<=z;j+=i) seen[j]=true;
    }
    return ps;
}
// ceil(2^64/q) gives the exact quotient after truncation for k<2^32,
// since the error is <2^-32 and any nonzero distance to the next integer >=1/q.
template<typename Count>
void evaluate(u q, const vector<vector<u>>& groups, size_t i, size_t entry, Record& rec) {
    const wide f=UINT64_MAX/q+1;
    vector<Count> h(q);
    vector<Count> last;
    wide count=0;
    for(size_t j=groups.size(); j-->entry; ){
        count+=groups[j].size();
        for (u k:groups[j]){
            const u div=static_cast<u>((__uint128_t(f)*k)>>64);
            ++h[k-div*q];
        }
        if(j+1==groups.size()) last=h;
    }
    // A site k contributes at 6k-1, and its co-contributor there has
    // index k-1/3. Every residue is visited exactly once.
    rec.before=static_cast<u>(count);
    const u third=(q%3==1?2*q+1:q+1)/3;
    assert(3*third%q==1);
    u l=q-third, a=q-1;
    for (u k=0;k<q;++k){
        u hits=h[k]+u(h[l]);
        if (a==0 && entry==i) assert(hits==groups[i].size());
        if (hits>=rec.peak){
            if (hits>rec.peak) rec.ties.clear();
            rec.peak=hits;
            rec.ties.emplace_back(a,last[k]+u(last[l]));
        }
        if (++l==q) l=0;
        a=(a+6)%q;
    }
    sort(rec.ties.begin(),rec.ties.end());
}
int main(int argc,char** argv){
    assert(argc>=3);
    const u z=atoi(argv[1]), jobs=atoi(argv[2]);
    assert(43<=z && z<=131040 && jobs>=1 && jobs<=10);
    auto start=chrono::steady_clock::now();
    auto seconds=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    const u lo=(z+1)/6+1, hi=(wide(z)*z-1)/6;
    auto ps=primes(z);
    const u n=ps.size();
    u skip=0, prod=1;
    while(skip<n && prod<=z/ps[skip]) prod*=ps[skip++];
    assert(skip>=1 && skip<n && n<65535);
    // Assign each grid point once, to its first failing prime or to group n.
    vector<vector<u>> groups(n+1);
    const u block=1u<<19;
    vector<uint16_t> first(block);
    for(u base=lo;base<=hi;base+=block){
        u len=min(block,hi-base+1);
        fill(first.begin(),first.begin()+len,uint16_t(n));
        for(u j=n;j-->0;){
            u q=ps[j], inv=(q%6==1?5*q+1:q+1)/6;
            assert(6*inv%q==1);
            for (u r:{inv,q-inv})
                for(u t=(r+q-base%q)%q;t<len;t+=q) first[t]=j;
        }
        for(u t=0;t<len;++t)
            if(first[t]>=skip) groups[first[t]].push_back(base+t);
    }
    fprintf(stderr,"%u: %zu terminal sites after %.2fs\n",z,groups.back().size(),seconds());
    vector<u> entry(n);
    for(u j=0;j<n;++j)entry[j]=j;
    if(argc>3){
        u index=skip, previous=ps[skip-1];
        for(int arg=3;arg<argc;++arg){
            const u cutoff=atoi(argv[arg]), start=index;
            assert(previous<cutoff && cutoff<=z);
            while(index<n && ps[index]<=cutoff)entry[index++]=start;
            assert(index>start);
            previous=cutoff;
        }
        assert(previous==z && index==n);
    }
    vector<Record> records(n);
    atomic<u> next{skip}, done{0};
    auto run=[&](){
        while(true){
            u j=next++;
            if(j>=n) break;
            u q=ps[j];
            if((hi-lo)/q+1<=65535) evaluate<uint16_t>(q,groups,j,entry[j],records[j]);
            else evaluate<uint32_t>(q,groups,j,entry[j],records[j]);
            u d=++done;
            if(d%500==0) fprintf(stderr,"%u: %u/%u after %.2fs\n",z,d,n-skip,seconds());
        }
    };
    vector<thread> workers;
    for(u t=0;t<jobs;t++) workers.emplace_back(run);
    for(auto& t:workers)t.join();
    if(argc>3){
        printf("z,q,first,R,M\n");
        for(u j=skip;j<n;++j)printf("%u,%u,%u,%u,%u\n",z,ps[j],ps[entry[j]],records[j].before,records[j].peak);
        return 0;
    }
    printf("z,w,H,q,R,d,M,a,terminal\n");
    for(u j=skip;j<n;++j)
        for(auto pair:records[j].ties)
            printf("%u,%u,%u,%u,%u,%zu,%u,%u,%u\n",z,ps[skip-1],hi-lo+1,ps[j],
                   records[j].before,groups[j].size(),records[j].peak,pair.first,pair.second);
    fprintf(stderr,"%u completed in %.2fs\n",z,seconds());
}
