#include <stdio.h>
#include <stdint.h>
#define MAXT 200000
int n,NT; unsigned char sig[MAXT][16]; int add[16][16]; uint64_t tm[MAXT][3];
static void load(const char*tf,const char*af){FILE*f=fopen(tf,"r");int v;NT=0;while(fscanf(f,"%d",&v)==1){sig[NT][0]=v;for(int i=1;i<n;i++){fscanf(f,"%d",&v);sig[NT][i]=v;}NT++;}fclose(f);
 f=fopen(af,"r");for(int x=0;x<n;x++)for(int y=0;y<n;y++)fscanf(f,"%d",&add[x][y]);fclose(f);
 for(int t=0;t<NT;t++){tm[t][0]=tm[t][1]=tm[t][2]=0;for(int x=0;x<n;x++){int c=x*n+sig[t][x];tm[t][c>>6]|=1ULL<<(c&63);}}}
static inline int pc3(const uint64_t*a,const uint64_t*b){return __builtin_popcountll(a[0]&b[0])+__builtin_popcountll(a[1]&b[1])+__builtin_popcountll(a[2]&b[2]);}
