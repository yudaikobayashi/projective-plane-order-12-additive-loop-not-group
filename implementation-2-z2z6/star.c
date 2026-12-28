// count stars at O: exact cover of cells not in row0/col0/sym0 by (T\O), T transversal through O
// usage: star.exe n tfile [outfile]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXR 20000
int n, R; int sig[MAXR][16];
// simple DLX
#define MAXN 400000
int L[MAXN],Rr[MAXN],U[MAXN],D[MAXN],C[MAXN],RowOf[MAXN],S[300],nn;
long long cnt=0; int sol[16],depth; FILE*fo;
void cover(int c){Rr[L[c]]=Rr[c];L[Rr[c]]=L[c];for(int i=D[c];i!=c;i=D[i])for(int j=Rr[i];j!=i;j=Rr[j]){U[D[j]]=U[j];D[U[j]]=D[j];S[C[j]]--;}}
void uncover(int c){for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){S[C[j]]++;U[D[j]]=j;D[U[j]]=j;}Rr[L[c]]=c;L[Rr[c]]=c;}
void search(){ if(Rr[0]==0){cnt++; if(fo){for(int i=0;i<depth;i++)fprintf(fo,"%d ",sol[i]);fprintf(fo,"\n");} return;}
 int c=Rr[0],best=c; for(;c;c=Rr[c]) if(S[c]<S[best])best=c; c=best; if(S[c]==0)return; cover(c);
 for(int r=D[c];r!=c;r=D[r]){sol[depth++]=RowOf[r]; for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]); search(); for(int j=L[r];j!=r;j=L[j])uncover(C[j]); depth--;}
 uncover(c);}
int main(int argc,char**argv){ n=atoi(argv[1]); FILE*f=fopen(argv[2],"r"); R=0; while(1){int ok=1;for(int i=0;i<n;i++)if(fscanf(f,"%d",&sig[R][i])!=1){ok=0;break;} if(!ok)break; R++;} fclose(f);
 fo=argc>3?fopen(argv[3],"w"):NULL;
 // need symbol function: recompute via group? we only need cells; cells = (x,sig[x]) x=1..n-1. column ids: cells (x,y) with x!=0,y!=0, and symbol != 0.
 // we identify allowed cells as union of cells in the transversals (must equal (n-1)(n-2)); map cell->col index
 int colid[64][64]; memset(colid,0,sizeof colid); int nc=0;
 for(int r=0;r<R;r++)for(int x=1;x<n;x++){int y=sig[r][x]; if(!colid[x][y])colid[x][y]=++nc;}
 fprintf(stderr,"rows=%d cols=%d (expect %d)\n",R,nc,(n-1)*(n-2));
 for(int c=0;c<=nc;c++){L[c]=c-1;Rr[c]=c+1;U[c]=D[c]=c;C[c]=c;S[c]=0;} L[0]=nc;Rr[nc]=0; nn=nc+1;
 for(int r=0;r<R;r++){int first=-1; for(int x=1;x<n;x++){int c=colid[x][sig[r][x]]; int k=nn++; C[k]=c;RowOf[k]=r; U[k]=U[c];D[k]=c;D[U[c]]=k;U[c]=k;S[c]++; if(first<0){first=k;L[k]=Rr[k]=k;}else{L[k]=L[first];Rr[k]=first;Rr[L[first]]=k;L[first]=k;}}}
 search(); printf("stars=%lld\n",cnt); if(fo)fclose(fo);}
