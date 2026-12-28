// count transversals of Cayley table of abelian group Z_m1 x ... ; through-origin list
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n, nf, mod[8]; int add[64][64];
int decode(int x,int*d){for(int i=nf-1;i>=0;i--){d[i]=x%mod[i];x/=mod[i];}return 0;}
int encode(int*d){int x=0;for(int i=0;i<nf;i++)x=x*mod[i]+d[i];return x;}
long long total=0, thru=0; int sig[64]; int usedc[64], useds[64]; FILE*fo;
void dfs(int r){ if(r==n){total++; if(sig[0]==0){thru++; if(fo){for(int i=0;i<n;i++)fprintf(fo,"%d ",sig[i]);fprintf(fo,"\n");}} return;}
 for(int c=0;c<n;c++) if(!usedc[c]){int s=add[r][c]; if(useds[s])continue; usedc[c]=useds[s]=1; sig[r]=c; dfs(r+1); usedc[c]=useds[s]=0;}}
int main(int argc,char**argv){ nf=argc-2; n=1; for(int i=0;i<nf;i++){mod[i]=atoi(argv[i+1]);n*=mod[i];}
 fo=fopen(argv[argc-1],"w");
 for(int x=0;x<n;x++)for(int y=0;y<n;y++){int a[8],b[8],c[8];decode(x,a);decode(y,b);for(int i=0;i<nf;i++)c[i]=(a[i]+b[i])%mod[i];add[x][y]=encode(c);}
 dfs(0); printf("n=%d total=%lld through_origin=%lld ratio=%.3f\n",n,total,thru,(double)total/thru); fclose(fo);}
