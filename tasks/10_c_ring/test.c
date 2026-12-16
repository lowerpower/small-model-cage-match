#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void){
  uint8_t st[7], t[64], m[64]; ring_t r; ring_init(&r,st,7);
  assert(ring_write(&r,(const uint8_t*)"abcde",5)==5); assert(ring_read(&r,t,3)==3&&!memcmp(t,"abc",3));
  assert(ring_write(&r,(const uint8_t*)"fghijk",6)==5); assert(r.count==7&&r.head==3);
  assert(ring_peek(&r,2,t,64)==5&&!memcmp(t,"fghij",5)); assert(ring_find(&r,'i')==5&&ring_find(&r,'z')==-1&&ring_find(&r,'a')==-1);
  assert(ring_peek(&r,7,t,1)==0&&ring_peek(&r,100,t,1)==0); assert(ring_read(&r,NULL,2)==2); assert(ring_read(&r,t,64)==5&&!memcmp(t,"fghij",5)); assert(ring_read(&r,t,1)==0);
  ring_t z; ring_init(&z,NULL,0); assert(ring_write(&z,t,3)==0&&ring_read(&z,t,3)==0&&ring_find(&z,1)==-1&&ring_peek(&z,0,t,1)==0);
  srand(7); uint8_t s2[13]; ring_init(&r,s2,13); size_t mc=0; 
  for(int i=0;i<200000;i++){ size_t n=rand()%20; 
    if(rand()&1){ uint8_t w[20]; for(size_t j=0;j<n;j++) w[j]=rand()%9; size_t e=n<13-mc?n:13-mc; assert(ring_write(&r,w,n)==e); memcpy(m+mc,w,e); mc+=e; }
    else { size_t e=n<mc?n:mc; assert(ring_read(&r,t,n)==e&&!memcmp(t,m,e)); memmove(m,m+e,mc-e); mc-=e; }
    assert(r.count==mc&&r.head<13); size_t o=rand()%15; size_t e=o<mc?mc-o:0; if(e>4)e=4; assert(ring_peek(&r,o,t,4)==e&&(e==0||!memcmp(t,m+o,e)));
    uint8_t v=rand()%9; long f=-1; for(size_t j=0;j<mc;j++) if(m[j]==v){f=(long)j;break;} assert(ring_find(&r,v)==f); }
  puts("PASS"); return 0; }
