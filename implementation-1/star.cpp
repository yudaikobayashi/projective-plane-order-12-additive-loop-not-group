// star.cpp: for a Latin square M (loop table, identity 0), enumerate the "stars" at cell (0,0):
// sets of n-2 transversals through (0,0), pairwise meeting only there (they then cover every cell
// outside row 0, column 0, symbol 0 exactly once). Necessary for the 3-net of M to lie in an affine plane of order n.
// usage: star table.txt [out.txt] [maxsol]
#include <bits/stdc++.h>
using namespace std;
int n; int M[20][20];
vector<array<int,20>> T; // T[i][x]=theta(x)
vector<vector<int>> cellopts; // options per cell
long long nsol=0, nodes=0, maxsol=1000000; FILE* fo=nullptr;
vector<int> chosen;
void rec(vector<int>& alive, vector<char>& covered, int depth){
    nodes++;
    if(depth==n-2){ nsol++; if(fo && nsol<=maxsol){ for(int c:chosen) fprintf(fo,"%d ",c); fprintf(fo,"\n"); } return; }
    // count per cell
    static thread_local vector<int> dummy;
    vector<int> cnt(n*n,0);
    for(int t:alive) for(int x=1;x<n;x++) cnt[x*n+T[t][x]]++;
    int best=-1,bc=INT_MAX;
    for(int x=1;x<n;x++)for(int y=1;y<n;y++){ if(M[x][y]==0||covered[x*n+y])continue; if(cnt[x*n+y]<bc){bc=cnt[x*n+y];best=x*n+y;} }
    if(bc==0) return;
    int bx=best/n, by=best%n;
    for(int t:alive){ if(T[t][bx]!=by) continue;
        vector<int> na; na.reserve(alive.size()/4);
        for(int u:alive){ bool ok=true; for(int x=1;x<n;x++){ if(T[u][x]==T[t][x]||M[x][T[u][x]]==M[x][T[t][x]]){ok=false;break;} } if(ok) na.push_back(u);}        
        for(int x=1;x<n;x++) covered[x*n+T[t][x]]=1;
        chosen.push_back(t);
        rec(na,covered,depth+1);
        chosen.pop_back();
        for(int x=1;x<n;x++) covered[x*n+T[t][x]]=0;
    }
}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"r"); fscanf(f,"%d",&n); for(int i=0;i<n;i++)for(int j=0;j<n;j++)fscanf(f,"%d",&M[i][j]); fclose(f);
    if(argc>2) fo=fopen(argv[2],"w"); if(argc>3) maxsol=atoll(argv[3]);
    // enumerate normalized transversals
    array<int,20> th; th.fill(0); vector<char> uy(n,0),us(n,0); uy[0]=us[0]=1;
    function<void(int)> go=[&](int x){ if(x==n){T.push_back(th);return;} for(int y=1;y<n;y++){ int s=M[x][y]; if(uy[y]||us[s])continue; uy[y]=us[s]=1; th[x]=y; go(x+1); uy[y]=us[s]=0; } };
    go(1);
    printf("n=%d normalized transversals=%zu\n",n,T.size()); fflush(stdout);
    if(fo){ fprintf(fo,"# %zu transversals; each solution line lists n-2 transversal indices; transversals follow at end\n",T.size()); }
    vector<int> alive(T.size()); iota(alive.begin(),alive.end(),0); vector<char> cov(n*n,0);
    rec(alive,cov,0);
    printf("stars=%lld nodes=%lld\n",nsol,nodes);
    if(fo){ fprintf(fo,"# transversals\n"); for(auto&t:T){ fprintf(fo,"T"); for(int x=0;x<n;x++) fprintf(fo," %d",t[x]); fprintf(fo,"\n"); } fclose(fo);}    
}
