// Optional larger exact sweep of all shifts through z^2. No external inputs.
// Compile as C++17 with optimization. Supports only the two listed z.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using I = int64_t;
struct Test {
    int q;
    std::vector<I> loss[2];
};
static void check(bool b) { if (!b) std::abort(); }
static std::vector<Test> history(int z) {
    const int A=(z+1)/6+1, B=(z*z-1)/6, H=B-A+1;
    std::vector<int> pair, single;
    for(int k=A;k<=B;k++) {
        pair.push_back(6*k);
        single.push_back(6*k-1);
        single.push_back(6*k+1);
    }
    std::vector<Test> menu;
    int period=1;
    for (int q=5;q<=z;q++){
        bool prime=true;
        for(int p=2;p*p<=q;p++) if(q%p==0) prime=false;
        if(!prime) continue;
        if(period<=z) period*=q;
        I r=pair.size(), n=single.size();
        std::vector<I> f(q),e(q),d(q);
        I j=0;
        for(int v:pair) {
            int a=v%q, b=a?a-1:q-1, c=a+1==q?0:a+1;
            f[b]++; f[c]++;
            if(b&&c) pair[j++]=v;
        }
        pair.resize(j);
        j=0;
        for(int v:single) {
            int a=v%q;
            e[a]++;
            if(a) single[j++]=v;
        }
        single.resize(j);
        if(period<=z) continue;
        check((I)pair.size()==r-f[0] && (I)single.size()==n-e[0]);
        int bits=0; for(int p=q;p;p/=2) ++bits;
        check(10*(r-f[0])*q>=7LL*H*bits);
        for(int a=0;a<q;a++) d[a]=n*f[a]-2*r*e[a];
        I peak=*std::max_element(d.begin(),d.end());
        Test t; t.q=q;
        for(int a=0;a<q;a++) for(int s=0;s<2;s++){
            I v=s?d[a]:std::max<I>(0,d[a]);
            __int128 cost=(__int128)(peak-v)*100000000000000LL/(r*n);
            check(cost>=0 && cost<=300000000000000LL);
            t.loss[s].push_back((I)cost);
        }
        menu.push_back(std::move(t));
    }
    return menu;
}
struct Record {
    I best=INT64_MAX, second=INT64_MAX, arg=0;
    void add(I t,I d) {
        if(d<best){second=best; best=d; arg=t;}
        else if(d<second) second=d;
    }
};
static void test(int z){
    auto menu=history(z);
    std::printf("z=%d, m=%zu\n",z,menu.size()); std::fflush(stdout);
    int end=z*z;
    constexpr int W=32768;
    std::vector<I> sum(W);
    for(int s=0;s<2;s++){
        Record all,six;
        for(int l=-end;l<=end;l+=W) {
            int len=std::min(end-l+1,W);
            std::fill(sum.begin(),sum.end(),0);
            for(const Test& test:menu) {
                int q=test.q;
                int a=(l%q+q)%q, done=0;
                while(done<len){
                    int run=std::min(q-a,len-done);
                    I* __restrict target = sum.data()+done;
                    const I* __restrict src = test.loss[s].data()+a;
                    for(int i=0;i<run;i++) target[i]+=src[i];
                    done+=run; a=0;
                }
            }
            for(int i=0;i<len;i++){
                all.add(l+i,sum[i]);
                if((l+i)%6==0) six.add(l+i,sum[i]);
            }
        }
        for(const auto& r:{all,six}) {
            std::printf("%d %d %lld %lld %lld\n",z,s,(long long)r.arg,
                        (long long)r.best,(long long)(r.second-r.best));
            std::fflush(stdout);
        }
    }
}
int main(){test(5000);test(8192);}
