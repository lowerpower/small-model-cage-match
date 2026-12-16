#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void chk(const char*in,size_t n,const char*out,size_t m){ uint8_t e[2048],d[2048]; assert(cobs_encode((const uint8_t*)in,n,e,sizeof e)==m&&!memcmp(e,out,m)); assert(cobs_decode(e,m,d,sizeof d)==(long)n&&!memcmp(d,in,n)); }
int main(void){ uint8_t a[1200],e[1300],d[1300];
  chk("",0,"\x01",1); chk("\0",1,"\x01\x01",2); chk("\0\0",2,"\x01\x01\x01",3); chk("\x11\x22\0\x33",4,"\x03\x11\x22\x02\x33",5); chk("\x11\0\0\0",4,"\x02\x11\x01\x01\x01",5);
  for(int i=0;i<600;i++) a[i]=1+i%255; 
  assert(cobs_encode(a,254,e,1300)==255&&e[0]==0xFF); assert(cobs_encode(a,255,e,1300)==257&&e[0]==0xFF&&e[255]==2);
  a[254]=0; assert(cobs_encode(a,255,e,1300)==257&&e[255]==1&&e[256]==1); assert(cobs_decode(e,257,d,1300)==255&&!memcmp(a,d,255));
  assert(cobs_encode((const uint8_t*)"",0,e,0)==0&&cobs_encode((const uint8_t*)"ab",2,e,2)==0&&cobs_encode((const uint8_t*)"ab",2,e,3)==3);
  assert(cobs_decode((const uint8_t*)"",0,d,9)==-1&&cobs_decode((const uint8_t*)"\x03\x11",2,d,9)==-1&&cobs_decode((const uint8_t*)"\x02\0",2,d,9)==-1&&cobs_decode((const uint8_t*)"\0",1,d,9)==-1&&cobs_decode((const uint8_t*)"\x03\x11\x22",3,d,1)==-1&&cobs_decode((const uint8_t*)"\x01",1,d,0)==0);
  srand(3); for(int i=0;i<20000;i++){ size_t n=rand()%1100; int z=rand()%4; for(size_t j=0;j<n;j++) a[j]=z==0?rand():z==1?1+rand()%255:z==2?rand()%2:(rand()%300?7:0);
    uint8_t*x=malloc(n+n/254+2),*y=malloc(n+1); memset(x,0xAA,n+n/254+2); size_t m=cobs_encode(a,n,x,n+n/254+1); assert(m&&m<=n+n/254+1&&!memchr(x,0,m)&&x[n+n/254+1]==0xAA);
    assert(cobs_decode(x,m,y,n)==(long)n&&!memcmp(a,y,n)); uint8_t g[2]; if(m>3){ uint8_t*c=malloc(m-1); assert(cobs_encode(a,n,c,m-1)==0); free(c);} (void)g; free(x); free(y); }
  puts("PASS"); return 0; }
