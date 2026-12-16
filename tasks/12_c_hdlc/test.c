#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static long feed(hdlc_rx_t*r,const uint8_t*p,size_t n,int*bad,int*good){ long last=0; for(size_t i=0;i<n;i++){ long x=hdlc_rx_byte(r,p[i]); if(x<0)++*bad; if(x>0){++*good; last=x;} } return last; }
static uint16_t fcs(const uint8_t*p,size_t n){ uint16_t f=0xFFFF; while(n--){ f^=*p++; for(int i=0;i<8;i++) f=f&1?(f>>1)^0x8408:f>>1; } return f^0xFFFF; }
int main(void){ uint8_t o[4096],b[600],p[512]; hdlc_rx_t r; int bad=0,good=0;
  size_t n=hdlc_encode((const uint8_t*)"123456789",9,o,sizeof o); assert(n==13&&o[0]==0x7E&&o[12]==0x7E&&o[10]==0x6E&&o[11]==0x90); assert(fcs((const uint8_t*)"123456789",9)==0x906E);
  assert(hdlc_encode((const uint8_t*)"123456789",9,o,12)==0&&hdlc_encode((const uint8_t*)"123456789",9,o,13)==13);
  n=hdlc_encode((const uint8_t*)"\x7e\x7d\x03\x20",4,o,sizeof o); assert(o[1]==0x7D&&o[2]==0x5E&&o[3]==0x7D&&o[4]==0x5D&&o[5]==0x7D&&o[6]==0x23&&o[7]==0x20);
  hdlc_rx_init(&r,b,sizeof b); assert(feed(&r,o,n,&bad,&good)==4&&good==1&&bad==0&&!memcmp(b,"\x7e\x7d\x03\x20",4));
  uint8_t q[64]; n=hdlc_encode((const uint8_t*)"123456789",9,o,sizeof o); 
  memcpy(q,o,n); memcpy(q+n,o+1,n-1); good=bad=0; assert(feed(&r,q,2*n-1,&bad,&good)==9&&good==2&&bad==0);
  good=bad=0; feed(&r,(const uint8_t*)"\x7e\x7e\x7e",3,&bad,&good); assert(!good&&!bad);
  q[3]^=1; feed(&r,q,n,&bad,&good); assert(bad==1&&good==0); assert(feed(&r,o,n,&bad,&good)==9&&good==1&&bad==1);
  good=bad=0; feed(&r,(const uint8_t*)"\x7e" "ab\x7e",4,&bad,&good); assert(bad==1&&!good); feed(&r,(const uint8_t*)"\x7e" "abcd\x7d\x7e",7,&bad,&good); assert(bad==2&&!good); assert(feed(&r,o,n,&bad,&good)==9&&bad==2);
  good=bad=0; memcpy(q,o,5); q[5]=0x11; q[6]=0x13; memcpy(q+7,o+5,n-5); assert(feed(&r,q,n+2,&bad,&good)==9&&!bad);
  uint8_t sb[12]; sb[11]=0xAA; hdlc_rx_init(&r,sb,11); good=bad=0; assert(feed(&r,o,n,&bad,&good)==9&&!bad); hdlc_rx_init(&r,sb,10); sb[10]=0xAA; feed(&r,o,n,&bad,&good); assert(bad==1&&sb[10]==0xAA); n=hdlc_encode((const uint8_t*)"12345678",8,o,sizeof o); assert(feed(&r,o,n,&bad,&good)==8&&bad==1);
  srand(5); hdlc_rx_init(&r,b,sizeof b); for(int i=0;i<20000;i++){ size_t m=1+rand()%500; for(size_t j=0;j<m;j++) p[j]=rand(); n=hdlc_encode(p,m,o,sizeof o); for(size_t j=1;j+1<n;j++) assert(o[j]!=0x7E&&o[j]>=0x20); good=bad=0; assert(feed(&r,o,n,&bad,&good)==(long)m&&good==1&&!bad&&!memcmp(b,p,m)); }
  puts("PASS"); return 0; }
