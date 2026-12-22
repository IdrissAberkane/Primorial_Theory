// Read the CSV of static_counts.cpp on stdin, re-sieve the physical grid,
// recover all positive-demand terminal incidences and certify both capacities.
// c++ -std=c++17 -O3 static_assignment.cpp -o assign
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using u=uint32_t;
using wide=uint64_t;
struct Row {
    u q, phase, need, count, left, right;
    vector<u> ids;
};
using Seats=array<int,2>;
static_assert(sizeof(u)==4);

// Keep the matching in site order. A BFS step from a row uses only
// incidences which that row does not already have.
struct Matcher {
    const vector<Row>& rows;
    int cap;
    vector<Seats> used;
    vector<int> prev;
    vector<u> via;
    vector<int> queue;
    vector<u> paid;
    Matcher(const vector<Row>& r, u n, int k) : rows(r), cap(k),
        used(n,Seats{-1,-1}),prev(r.size()),via(r.size()),paid(r.size()) {}
    void start(int i) {
        queue.push_back(i);
        prev[i]=i;
    }
    bool search() {
        for(size_t ptr=0;ptr<queue.size();++ptr){
            int i=queue[ptr];
            for(u v:rows[i].ids){
                auto& s=used[v];
                if(s[0]==i || s[1]==i)continue;
                if(s[cap-1]==-1){
                    s[s[0]<0?0:1]=i;
                    while(prev[i]!=i){
                        auto& t=used[via[i]];
                        assert(t[0]==i || t[1]==i);
                        t[t[0]==i?0:1]=prev[i];
                        i=prev[i];
                    }
                    ++paid[i];
                    return true;
                }
                for(int j=0;j<cap;++j){
                    int w=s[j];
                    if(prev[w]<0){
                        prev[w]=i;
                        via[w]=v;
                        queue.push_back(w);
                    }
                }
            }
        }
        return false;
    }
    void reset(){
        queue.clear();
        fill(prev.begin(),prev.end(),-1);
    }
    void verify(u z){
        wide bill=0,total=0;
        for(int i=int(rows.size())-1;i>=0;--i){
            const auto& r=rows[i];
            bill+=r.need;
            for(u v:r.ids){
                auto& s=used[v];
                if(s[cap-1]<0){
                    s[s[0]<0?0:1]=i;
                    if(++paid[i]==r.need)break;
                }
            }
            while(paid[i]<r.need){
                reset();
                start(i);
                if(!search())break;
            }
        }
        reset();
        for(size_t i=0;i<rows.size();++i){
            assert(paid[i]<=rows[i].need);
            if(paid[i]<rows[i].need) start(int(i));
            total+=paid[i];
        }
        assert(!search());
        // Verify a feasible primal against the regenerated arithmetic incidences.
        vector<u> check(paid.size());
        for(u v=0;v<used.size();++v){
            auto s=used[v];
            assert((s[1]==-1 || s[1]!=s[0]) && (cap==2 || s[1]==-1));
            for(int i:s) if(i>=0){
                const auto& ids=rows[i].ids;
                assert(binary_search(ids.begin(),ids.end(),v));
                ++check[i];
            }
        }
        assert(check==paid);
        // Emit the sizes of all incidence patterns on the dual obstruction.
        // Bit j means that the site belongs to reachable row j.
        assert(queue.size()<20);
        vector<u> patterns(used.size()), histogram(size_t(1)<<queue.size());
        wide required=0,space=0;
        for(u j=0;j<queue.size();++j){
            const auto& r=rows[queue[j]];
            required+=r.need;
            for(u v:r.ids) patterns[v]|=1u<<j;
        }
        for(u bit:patterns)++histogram[bit];
        for(u j=1;j<histogram.size();++j)
            space+=wide(histogram[j])*min(cap,__builtin_popcount(j));
        assert(required>=space && required-space==bill-total);
        printf("%u %d %zu %zu %llu %llu %zu\n",z,cap,used.size(),rows.size(),
               (unsigned long long)bill,(unsigned long long)total,queue.size());
        for(int i:queue)printf("%u %u\n",rows[i].q,rows[i].phase);
        for(u a:histogram)printf("%u ",a);
        printf("\n");
    }
};
int main(){
    vector<Row> rows;
    u z=0,w,h,q,before,loss,m,a,n;
    char header[128];
    assert(fgets(header,sizeof(header),stdin));
    u end=0;
    while(scanf("%u,%u,%u,%u,%u,%u,%u,%u,%u",&z,&w,&h,&q,&before,&loss,&m,&a,&n)==9){
        assert(43<=z && z<=131040 && w<q && q<=z && a<q && m>=loss);
        end=before-loss;
        if(m==loss)continue;
        u inv=(q%6==1?5*q+1:q+1)/6;
        u l=wide(inv)*(a+1)%q, r=wide(inv)*(a+q-1)%q;
        rows.push_back(Row{q,a,m-loss,n,l,r,{}});
        rows.back().ids.reserve(n);
    }
    assert(feof(stdin) && z>0 && end>0);
    vector<u> ps;
    for(u p=5;p<=z;p+=2){
        bool prime=true;
        for(u i=3;i*i<=p;i+=2) if(p%i==0){prime=false;break;}
        if(prime)ps.push_back(p);
    }
    u lo=(z+1)/6+1, hi=(wide(z)*z-1)/6;
    assert(hi-lo+1==h);
    const u block=1u<<18, gone=UINT32_MAX;
    vector<u> id(block);
    u sites=0;
    for(u base=lo;base<=hi;base+=block){
        u len=min(block,hi-base+1);
        fill(id.begin(),id.begin()+len,0);
        for(u p:ps){
            u inv=(p%6==1?5*p+1:p+1)/6;
            for(u r:{inv,p-inv})
                for(u t=(r+p-base%p)%p;t<len;t+=p) id[t]=gone;
        }
        for(u t=0;t<len;++t) if(id[t]!=gone)id[t]=sites++;
        for(Row& row:rows){
            for(u residue:{row.left,row.right}){
                for(u t=(residue+row.q-base%row.q)%row.q;t<len;t+=row.q){
                    if(id[t]!=gone)row.ids.push_back(id[t]);
                }
            }
        }
    }
    assert(sites==end);
    wide edges=0;
    for(Row& row:rows){
        assert(row.count==row.ids.size());
        edges+=row.ids.size();
        sort(row.ids.begin(),row.ids.end());
        assert(adjacent_find(row.ids.begin(),row.ids.end())==row.ids.end());
    }
    fprintf(stderr,"%u: %u sites, %llu edges\n",z,sites,(unsigned long long)edges);
    for(int k:{1,2})Matcher(rows,sites,k).verify(z);
}
