// blk.cpp -- hyperoval in a plane of order n: secant PQ gives a 1-factorization F of K_V (|V|=n).
// Block at Pa: matchings M_ab (b in V-a), perfect on V-{a,b}, rainbow w.r.t. F, pairwise edge-disjoint.
// Two blocks a,a': |M_ab & M_a'b'| <= 1 (b != b'), = 0 (b == b').
// Counts L_k = number of ways to add blocks at a = 0..k-1. Exact DFS for k=1; Knuth estimator for any k.
// usage: blk n seed mode K samples    mode: exact1 | knuth
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <random>
#include <cmath>
#include <algorithm>
typedef unsigned __int128 u128;
using namespace std;
int n; int eid[16][16]; int col[128]; vector<pair<int,int>> E;
mt19937_64 rng;
static inline int pc(u128 x){ return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64)); }
// random 1-factorization by randomized backtracking
bool rf_rec(int c, int usedV, vector<vector<int>>& F, vector<char>& usedE, long& budget){
    if(c==n-1) return true;
    if(usedV==(1<<n)-1) return rf_rec(c+1,0,F,usedE,budget);
    if(--budget<0) return false;
    int v=0; while(usedV>>v&1) v++;
    vector<int> nb; for(int w=v+1;w<n;w++) if(!(usedV>>w&1) && !usedE[eid[v][w]]) nb.push_back(w);
    shuffle(nb.begin(),nb.end(),rng);
    for(int w:nb){ int e=eid[v][w]; usedE[e]=1; col[e]=c; F[c].push_back(e);
        if(rf_rec(c,usedV|1<<v|1<<w,F,usedE,budget)) return true;
        F[c].pop_back(); usedE[e]=0; if(budget<0) return false; }
    return false;
}
void randomF(){ while(true){ vector<vector<int>> F(n-1); vector<char> u(E.size(),0); long budget=200000; if(rf_rec(0,0,F,u,budget)) return; } }
// rainbow perfect matchings of V-{a,b}
vector<u128> RM[16][16];
void gen(int a,int b,int usedV,u128 m,int cm){
    if(usedV==(1<<n)-1){ RM[a][b].push_back(m); return; }
    int v=0; while(usedV>>v&1) v++;
    for(int w=v+1;w<n;w++) if(!(usedV>>w&1)){ int e=eid[v][w]; if(cm>>col[e]&1) continue; gen(a,b,usedV|1<<v|1<<w,m|((u128)1<<e),cm|1<<col[e]); }
}
vector<vector<u128>> blocks; // blocks[k][b] = chosen M_{k,b}
u128 cur[16]; 
static inline bool ok(int k,int b,u128 m,u128 usedE){
    if(m&usedE) return false;
    for(int kk=0;kk<k;kk++) for(int bb=0;bb<n;bb++){ if(bb==kk) continue; u128 x=m&blocks[kk][bb]; if(bb==b){ if(x) return false; } else if(x&(x-1)) return false; }
    return true;
}
unsigned long long exact_rec(int k,int b,u128 usedE){
    if(b==n) return 1; if(b==k) return exact_rec(k,b+1,usedE);
    unsigned long long s=0;
    for(u128 m:RM[k][b]) if(ok(k,b,m,usedE)){ s+=exact_rec(k,b+1,usedE|m); }
    return s;
}
// Knuth estimate: returns product of branching factors along a random path through blocks 0..K-1; fills prod after each block
void knuth(int K, vector<double>& w){
    blocks.assign(K, vector<u128>(n,0)); double prod=1; w.assign(K,0);
    vector<u128> cand;
    for(int k=0;k<K;k++){ u128 usedE=0;
        // order b: most constrained first (dynamic)
        vector<int> todo; for(int b=0;b<n;b++) if(b!=k) todo.push_back(b);
        while(!todo.empty()){
            int bestb=-1; size_t bestc=~(size_t)0; vector<u128> bestcand;
            for(int b:todo){ cand.clear(); for(u128 m:RM[k][b]) if(ok(k,b,m,usedE)) cand.push_back(m);
                if(cand.size()<bestc){ bestc=cand.size(); bestb=b; bestcand=cand; if(bestc==0) break; } }
            if(bestc==0) return;
            // NOTE: dynamic variable ordering keeps the estimator unbiased (each leaf reached by exactly one path)
            prod*=bestc; u128 m=bestcand[rng()%bestc]; blocks[k][bestb]=m; usedE|=m; todo.erase(find(todo.begin(),todo.end(),bestb));
        }
        w[k]=prod;
    }
}
int main(int argc,char**argv){
    n=atoi(argv[1]); unsigned long long seed=atoll(argv[2]); string mode=argv[3]; int K=atoi(argv[4]); long S=atol(argv[5]);
    rng.seed(seed); for(int u=0;u<n;u++) for(int v=u+1;v<n;v++){ eid[u][v]=eid[v][u]=E.size(); E.push_back({u,v}); }
    randomF();
    for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(a!=b) gen(a,b,1<<a|1<<b,0,0);
    printf("n %d seed %llu rainbowPM(0,1) %zu\n",n,seed,RM[0][1].size());
    if(mode=="exact1"){ blocks.assign(1,vector<u128>(n,0)); printf("exact L1 = %llu\n",exact_rec(0,0,0)); }
    else { vector<double> sum(K,0),sq(K,0),w; vector<long> nz(K,0);
        for(long s=0;s<S;s++){ knuth(K,w); for(int k=0;k<K;k++){ sum[k]+=w[k]; sq[k]+=w[k]*w[k]; if(w[k]>0) nz[k]++; } }
        for(int k=0;k<K;k++){ double m=sum[k]/S, sd=sqrt(max(0.0,sq[k]/S-m*m)/S); printf("L%d est %.4g +- %.2g (log10 %.2f) nonzero %ld/%ld\n",k+1,m,sd,m>0?log10(m):-99,nz[k],S); } }
    return 0;
}
