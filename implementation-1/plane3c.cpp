// plane.cpp: exhaustive search for an affine plane of order n containing the 3-net of a group table.
// usage: plane table.txt tr.txt roots.txt CASE out.txt
// roots.txt: one integer per transversal = orbit root (min index in orbit) under the paratopism group.
// CASE i: the i-th orbit has a line; no line from earlier orbits. By translation the line passes through O=(0,0).
// Enumerate all stars at O (n-2 lines through O, pairwise disjoint elsewhere) containing a fixed rep T0, lines from orbits >= case.
// For each star: C = transversals not through O meeting every star line at most once (and allowed orbits).
// Necessary: every cell c != O lies on >= (n-2) or (n-3) members of C ... if a star survives it is written to out for a finishing step.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int n, M[20][20]; int NT; vector<array<signed char,20>> T; vector<int> root;
int W0, W; // words
vector<int> N0;            // indices of allowed transversals through O
vector<vector<u64>> dis;   // dis[i]: bitset over N0 of j disjoint from i off O
vector<vector<u64>> cmp;   // cmp[i]: bitset over NT of transversals (not through O, allowed) meeting N0[i] at most once
vector<vector<u64>> cell0; // cell0[c]: bitset over N0 of those containing cell c
vector<vector<u64>> cellT; // cellT[c]: bitset over NT
long long nodes=0, stars=0, pass1=0, pass2=0, full=0; int maxC=0; bool noprune=false; FILE* fo; int need;
int KK=1,RR=0; long long bpos=0; bool listonly=false; int chosen[20]; int DC=7; set<int> doneB; FILE* fp=nullptr; long long sn=0,sf=0,ss=0,sp=0; int sm=0;
static inline int pc(const u64*a,int w){int s=0;for(int i=0;i<w;i++)s+=__builtin_popcountll(a[i]);return s;}

// ---- exact finishing: does star + subset of cand form a plane? (pairs of non-collinear cells covered exactly once)
struct Fin {
    int m; vector<vector<int>> cl; vector<int> pid; // pid[a*n*n+b] -> pair index or -1
    vector<vector<int>> popt; vector<vector<int>> tp; // pair->options, option->pairs
    vector<char> alive, pcov; vector<int> cnt; vector<int> sel; long long fn=0;
    bool solve(){
        fn++;
        // choose uncovered pair with fewest alive options
        int best=-1,bc=INT_MAX;
        for(size_t p=0;p<popt.size();p++){ if(pcov[p])continue; if(cnt[p]<bc){bc=cnt[p];best=p;if(bc==0)return false;} }
        if(best<0) return true;
        vector<int> opts; for(int t:popt[best]) if(alive[t]) opts.push_back(t);
        for(int t:opts){
            // select t: cover its pairs, kill options sharing a pair
            vector<int> killed; 
            for(int p:tp[t]){ pcov[p]=1; for(int u:popt[p]) if(alive[u]){ alive[u]=0; killed.push_back(u); for(int q:tp[u]) cnt[q]--; } }
            sel.push_back(t);
            if(solve()) return true;
            sel.pop_back();
            for(int u:killed){ alive[u]=1; for(int q:tp[u]) cnt[q]++; }
            for(int p:tp[t]) pcov[p]=0;
        }
        return false;
    }
};
long long planes=0, finnodes=0;
bool finish(const vector<int>& star, const vector<int>& cand){
    int N=n*n; Fin F; F.pid.assign(N*N,-1); int np=0;
    vector<char> starcov(N*N,0);
    for(int t:star){ for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){ int a=x*n+T[t][x], b=y*n+T[t][y]; starcov[a*N+b]=1; } }
    for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){ int xa=a/n,ya=a%n,xb=b/n,yb=b%n; if(xa==xb||ya==yb||M[xa][ya]==M[xb][yb])continue; if(starcov[a*N+b])continue; F.pid[a*N+b]=np++; }
    F.popt.assign(np,{}); F.m=cand.size(); F.tp.assign(F.m,{});
    for(int k=0;k<F.m;k++){ int t=cand[k]; for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){ int a=x*n+T[t][x], b=y*n+T[t][y]; int p=F.pid[a*N+b]; if(p<0){ /* shares a pair with a star line: impossible by construction */ F.tp[k].clear(); goto next; } F.tp[k].push_back(p);} 
        for(int p:F.tp[k]) F.popt[p].push_back(k);
        next:; }
    F.alive.assign(F.m,1); for(int k=0;k<F.m;k++) if(F.tp[k].empty()) F.alive[k]=0;
    F.pcov.assign(np,0); F.cnt.assign(np,0); for(int p=0;p<np;p++) F.cnt[p]=F.popt[p].size();
    bool r=F.solve(); finnodes+=F.fn;
    if(r){ planes++; fprintf(fo,"PLANE"); for(int t:star)fprintf(fo," %d",t); for(int k:F.sel)fprintf(fo," %d",cand[k]); fprintf(fo,"\n"); fflush(fo);} 
    return r;
}
void rec(int depth, const vector<u64>& alive, const vector<u64>& C, vector<char>& cov){
    nodes++;
    if(depth==n-2 && getenv("COUNTONLY")){ full++; return; }
    if(depth==n-2){ full++; int q=pc(C.data(),W); if(q>maxC)maxC=q; if(noprune) return; }
    if(depth>=DC && !noprune){ if(pc(C.data(),W)<need) return; }
    if(depth==n-2){
        stars++; pass1++;
        // per-cell test
        for(int c=1;c<n*n;c++){ int x=c/n,y=c%n; int cnt=0; const u64*b=cellT[c].data(); for(int i=0;i<W;i++)cnt+=__builtin_popcountll(b[i]&C[i]);
            int req=(x==0||y==0||M[x][y]==0)?n-2:n-3; if(cnt<req) return; }
        { vector<int> st, cd; for(int i=0;i<n-2;i++) st.push_back(N0[chosen[i]]); for(int t=0;t<NT;t++) if(C[t>>6]>>(t&63)&1) cd.push_back(t);
          if(finish(st,cd)) pass2++; }
        return; }
    int best=-1,bc=INT_MAX;
    for(int x=1;x<n;x++)for(int y=1;y<n;y++){ int c=x*n+y; if(M[x][y]==0||cov[c])continue; int cnt=0; const u64*b=cell0[c].data(); for(int i=0;i<W0;i++)cnt+=__builtin_popcountll(b[i]&alive[i]); if(cnt<bc){bc=cnt;best=c; if(!cnt) return;} }
    vector<u64> na(W0), nC(W);
    for(int w=0;w<W0;w++){ u64 m=alive[w]&cell0[best][w]; while(m){ int i=w*64+__builtin_ctzll(m); m&=m-1;
        for(int k=0;k<W0;k++) na[k]=alive[k]&dis[i][k];
        if(depth+1>DC){ for(int k=0;k<W;k++) nC[k]=C[k]&cmp[i][k]; }
        else if(depth+1==DC){ chosen[depth]=i; for(int k=0;k<W;k++){ u64 v=cmp[chosen[0]][k]; for(int j=1;j<=depth;j++) v&=cmp[chosen[j]][k]; nC[k]=v; } }
        for(int x=1;x<n;x++) cov[x*n+T[N0[i]][x]]=1;
        if(depth==1 && listonly){ printf("B %d\n",i); for(int x=1;x<n;x++) cov[x*n+T[N0[i]][x]]=0; continue; }
        if(depth==1 && fp){ long long bp=bpos++; if(doneB.count(i) || bp%KK!=RR){ for(int x=1;x<n;x++) cov[x*n+T[N0[i]][x]]=0; continue;} nodes=full=stars=pass2=0; maxC=0; }
        chosen[depth]=i; rec(depth+1,na,nC,cov);
        if(depth==1 && fp){ fprintf(fp,"%d %lld %lld %lld %lld %d\n",i,nodes,full,stars,pass2,maxC); fflush(fp); sn+=nodes;sf+=full;ss+=stars;sp+=pass2;sm=max(sm,maxC);} 
        for(int x=1;x<n;x++) cov[x*n+T[N0[i]][x]]=0; } }
}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"r"); fscanf(f,"%d",&n); for(int i=0;i<n;i++)for(int j=0;j<n;j++)fscanf(f,"%d",&M[i][j]); fclose(f);
    f=fopen(argv[2],"r"); { array<signed char,20> t; int v; while(true){ bool ok=true; for(int i=0;i<n;i++){ if(fscanf(f,"%d",&v)!=1){ok=false;break;} t[i]=v;} if(!ok)break; T.push_back(t);} } fclose(f); NT=T.size();
    f=fopen(argv[3],"r"); root.resize(NT); for(int i=0;i<NT;i++) fscanf(f,"%d",&root[i]); fclose(f);
    int cs=atoi(argv[4]);
    if(argc>=8){KK=atoi(argv[6]);RR=atoi(argv[7]);} if(KK==0){listonly=true;KK=1;}
    for(int a=8;a<argc;a++){ FILE*g=fopen(argv[a],"r"); if(g){ int i,m; long long q,b,c,d; while(fscanf(g,"%d %lld %lld %lld %lld %d",&i,&q,&b,&c,&d,&m)==6) doneB.insert(i); fclose(g);} }
    string pf=string(argv[5])+".prog"; if(cs>=0){ FILE*g=fopen(pf.c_str(),"r"); if(g){ int i,m; long long a,b,c,d; while(fscanf(g,"%d %lld %lld %lld %lld %d",&i,&a,&b,&c,&d,&m)==6){doneB.insert(i);sn+=a;sf+=b;ss+=c;sp+=d;sm=max(sm,m);} fclose(g);} fp=fopen(pf.c_str(),"a"); }
    fo=fopen(argv[5],"a");
    int nrep=0; for(int i=0;i<NT;i++) nrep=max(nrep,root[i]+1); vector<int> reps(nrep);
    if(cs<0){noprune=true;cs=0;}
    if(n<10) DC=2;
    int r0=cs; need=n*(n-2)-(n-2); if(getenv("COUNTONLY")) need=-1;
    // rep through O in orbit r0
    int t0=-1; for(int i=0;i<NT;i++) if(root[i]==r0 && T[i][0]==0){t0=i;break;} if(getenv("T0OVR")) t0=atoi(getenv("T0OVR"));
    for(int i=0;i<NT;i++) if(root[i]>=r0 && T[i][0]==0) N0.push_back(i);
    int n0=N0.size(); W0=(n0+63)/64; W=(NT+63)/64;
    printf("NT=%d orbits=%zu case=%d r0=%d t0=%d n0=%d\n",NT,reps.size(),cs,r0,t0,n0); fflush(stdout);
    // cell -> transversal bitsets
    cellT.assign(n*n,vector<u64>(W,0)); cell0.assign(n*n,vector<u64>(W0,0));
    for(int t=0;t<NT;t++) for(int x=0;x<n;x++) cellT[x*n+T[t][x]][t>>6]|=1ULL<<(t&63);
    for(int i=0;i<n0;i++) for(int x=0;x<n;x++) cell0[x*n+T[N0[i]][x]][i>>6]|=1ULL<<(i&63);
    vector<u64> allowed(W,0); for(int t=0;t<NT;t++) if(root[t]>=r0 && T[t][0]!=0) allowed[t>>6]|=1ULL<<(t&63);
    dis.assign(n0,vector<u64>(W0)); cmp.assign(n0,vector<u64>(W));
    for(int i=0;i<n0;i++){
        const auto&t=T[N0[i]];
        // dis: not containing any cell of t except O
        vector<u64> bad(W0,0); for(int x=1;x<n;x++){ auto&b=cell0[x*n+t[x]]; for(int k=0;k<W0;k++)bad[k]|=b[k]; }
        for(int k=0;k<W0;k++) dis[i][k]=~bad[k]; // garbage bits beyond n0 harmless after AND with alive
        // cmp: meets t in <=1 cells: one / two-or-more accumulators
        vector<u64> one(W,0), two(W,0);
        for(int x=0;x<n;x++){ auto&b=cellT[x*n+t[x]]; for(int k=0;k<W;k++){ two[k]|=one[k]&b[k]; one[k]|=b[k]; } }
        for(int k=0;k<W;k++) cmp[i][k]=allowed[k]&~two[k];
    }
    int i0=-1; for(int i=0;i<n0;i++) if(N0[i]==t0) i0=i;
    vector<u64> alive(W0,0); for(int i=0;i<n0;i++) alive[i>>6]|=1ULL<<(i&63);
    vector<u64> na(W0), nC(W); for(int k=0;k<W0;k++) na[k]=alive[k]&dis[i0][k]; for(int k=0;k<W;k++) nC[k]=cmp[i0][k];
    vector<char> cov(n*n,0); for(int x=1;x<n;x++) cov[x*n+T[t0][x]]=1; chosen[0]=i0;
    if(noprune){ vector<char> c0(n*n,0); vector<u64> CC(W,~0ULL); rec(0,alive,CC,c0);} else
    rec(1,na,nC,cov);
    if(fp){nodes=sn;full=sf;stars=ss;pass2=sp;maxC=sm;}
    printf("RESULT case=%d nodes=%lld allstars=%lld maxC=%d stars_passing_count=%lld survivors=%lld\n",cs,nodes,full,maxC,stars,pass2);
    fprintf(fo,"DONE case=%d nodes=%lld allstars=%lld maxC=%d stars_passing_count=%lld survivors=%lld\n",cs,nodes,full,maxC,stars,pass2); fclose(fo);
}
