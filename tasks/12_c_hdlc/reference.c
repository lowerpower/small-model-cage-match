#include <stddef.h>
#include <stdint.h>
static uint16_t fcs16(uint16_t f,uint8_t b){ f^=b; for(int i=0;i<8;i++) f=f&1?(uint16_t)((f>>1)^0x8408):f>>1; return f; }
static int pb(uint8_t b,uint8_t*o,size_t*n,size_t c){ if(b==0x7E||b==0x7D||b<0x20){ if(*n+2>c)return 0; o[(*n)++]=0x7D; o[(*n)++]=b^0x20; } else { if(*n+1>c)return 0; o[(*n)++]=b; } return 1; }
size_t hdlc_encode(const uint8_t*p,size_t l,uint8_t*o,size_t c){ size_t n=0; uint16_t f=0xFFFF; if(c<2)return 0; o[n++]=0x7E; for(size_t i=0;i<l;i++){ f=fcs16(f,p[i]); if(!pb(p[i],o,&n,c))return 0; } f^=0xFFFF; if(!pb(f&0xFF,o,&n,c)||!pb(f>>8,o,&n,c)||n+1>c)return 0; o[n++]=0x7E; return n; }
typedef struct { uint8_t *buf; size_t cap; size_t len; int escaped; int overflow; } hdlc_rx_t;
void hdlc_rx_init(hdlc_rx_t*r,uint8_t*b,size_t c){ r->buf=b; r->cap=c; r->len=0; r->escaped=0; r->overflow=0; }
long hdlc_rx_byte(hdlc_rx_t*r,uint8_t b){ if(b==0x7E){ size_t n=r->len; int e=r->escaped,v=r->overflow; r->len=0; r->escaped=0; r->overflow=0; if(!n&&!e&&!v)return 0; if(e||v||n<3)return -1; uint16_t f=0xFFFF; for(size_t i=0;i<n;i++) f=fcs16(f,r->buf[i]); return f==0xF0B8?(long)n-2:-1; }
 if(b<0x20)return 0; if(b==0x7D){ r->escaped=1; return 0; } if(r->escaped){ b^=0x20; r->escaped=0; } if(r->len>=r->cap){ r->overflow=1; return 0; } r->buf[r->len++]=b; return 0; }
