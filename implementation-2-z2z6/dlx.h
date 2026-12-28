// minimal DLX structure (reentrant via struct)
#include <stdlib.h>
#include <string.h>
typedef struct { int *L,*R,*U,*D,*C,*Row,*S; int nn,ncol,cap; } DLX;
static void dlx_init(DLX*d,int ncol,int cap){d->cap=cap;d->ncol=ncol;d->L=malloc(cap*4);d->R=malloc(cap*4);d->U=malloc(cap*4);d->D=malloc(cap*4);d->C=malloc(cap*4);d->Row=malloc(cap*4);d->S=calloc(ncol+1,4);
 for(int c=0;c<=ncol;c++){d->L[c]=c-1;d->R[c]=c+1;d->U[c]=d->D[c]=c;d->C[c]=c;}d->L[0]=ncol;d->R[ncol]=0;d->nn=ncol+1;}
static void dlx_free(DLX*d){free(d->L);free(d->R);free(d->U);free(d->D);free(d->C);free(d->Row);free(d->S);}
static void dlx_row(DLX*d,int row,int*cols,int k){int first=-1;for(int i=0;i<k;i++){int c=cols[i],x=d->nn++;d->C[x]=c;d->Row[x]=row;d->U[x]=d->U[c];d->D[x]=c;d->D[d->U[c]]=x;d->U[c]=x;d->S[c]++;
 if(first<0){first=x;d->L[x]=d->R[x]=x;}else{d->L[x]=d->L[first];d->R[x]=first;d->R[d->L[first]]=x;d->L[first]=x;}}}
static inline void dlx_cover(DLX*d,int c){int*L=d->L,*R=d->R,*U=d->U,*D=d->D,*C=d->C,*S=d->S;R[L[c]]=R[c];L[R[c]]=L[c];for(int i=D[c];i!=c;i=D[i])for(int j=R[i];j!=i;j=R[j]){U[D[j]]=U[j];D[U[j]]=D[j];S[C[j]]--;}}
static inline void dlx_uncover(DLX*d,int c){int*L=d->L,*R=d->R,*U=d->U,*D=d->D,*C=d->C,*S=d->S;for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){S[C[j]]++;U[D[j]]=j;D[U[j]]=j;}R[L[c]]=c;L[R[c]]=c;}
static inline int dlx_choose(DLX*d){int c=d->R[0],b=c;for(;c;c=d->R[c])if(d->S[c]<d->S[b]){b=c;if(d->S[c]<=1)break;}return b;}
typedef struct { long long sols,nodes,limit; int sol[200],depth; void(*onsol)(int*,int); } DLXRun;
static void dlx_search(DLX*d,DLXRun*r){r->nodes++;if(r->limit&&r->nodes>r->limit)return;if(d->R[0]==0){r->sols++;if(r->onsol)r->onsol(r->sol,r->depth);return;}
 int c=dlx_choose(d);if(d->S[c]==0)return;dlx_cover(d,c);
 for(int x=d->D[c];x!=c;x=d->D[x]){r->sol[r->depth++]=d->Row[x];for(int j=d->R[x];j!=x;j=d->R[j])dlx_cover(d,d->C[j]);dlx_search(d,r);for(int j=d->L[x];j!=x;j=d->L[j])dlx_uncover(d,d->C[j]);r->depth--;}
 dlx_uncover(d,c);}
