#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
int main(int argc,char**argv){
 int N=atoi(argv[1]); long long MAXV=atoll(argv[2]);
 int *a=malloc(sizeof(int)*(N+1));
 uint64_t *D=calloc((MAXV>>6)+1,8);
 a[1]=1; int n=1; long long checks=0,cands=0;
 struct timespec t0; clock_gettime(CLOCK_MONOTONIC,&t0);
 for(n=2;n<=N;n++){
   long long x=a[n-1]+1;
   for(;;x++){ cands++; int ok=1;
     for(int i=n-1;i>=1;i--){ checks++; long long d=x-a[i]; if(d<=MAXV && ((D[d>>6]>>(d&63))&1)){ok=0;break;} }
     if(ok) break;
   }
   a[n]=(int)x;
   for(int i=1;i<n;i++){ long long d=x-a[i]; if(d<=MAXV) D[d>>6]|=(1ULL<<(d&63)); }
   if(n%100==0){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); double el=(t.tv_sec-t0.tv_sec)+(t.tv_nsec-t0.tv_nsec)/1e9;
     printf("n=%d a=%lld c=%.6f checks=%lld cands=%lld elapsed=%.1f\n",n,x,6.0*x/((double)n*n*n),checks,cands,el); fflush(stdout); }
 }
 printf("FINAL n=%d a=%d\n",N,a[N]);
 // dump terms
 FILE*f=fopen(argv[3],"w"); for(int i=1;i<=N;i++) fprintf(f,"%d %d\n",i,a[i]); fclose(f);
 return 0;
}
