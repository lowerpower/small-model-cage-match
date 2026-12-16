#include <stddef.h>
#include <stdint.h>
#include <string.h>
typedef struct { uint8_t *buf; size_t cap; size_t head; size_t count; } ring_t;
void ring_init(ring_t *r, uint8_t *s, size_t cap){ r->buf=s; r->cap=cap; r->head=0; r->count=0; }
size_t ring_write(ring_t *r,const uint8_t*s,size_t n){ size_t f=r->cap-r->count; if(n>f)n=f; if(!n)return 0; size_t t=(r->head+r->count)%r->cap,a=r->cap-t; if(a>n)a=n; memcpy(r->buf+t,s,a); if(n>a)memcpy(r->buf,s+a,n-a); r->count+=n; return n; }
size_t ring_peek(const ring_t *r,size_t o,uint8_t*d,size_t n){ if(o>=r->count)return 0; if(n>r->count-o)n=r->count-o; if(!n)return 0; size_t t=(r->head+o)%r->cap,a=r->cap-t; if(a>n)a=n; memcpy(d,r->buf+t,a); if(n>a)memcpy(d+a,r->buf,n-a); return n; }
size_t ring_read(ring_t *r,uint8_t*d,size_t n){ if(n>r->count)n=r->count; if(!n)return 0; if(d)ring_peek(r,0,d,n); r->head=(r->head+n)%r->cap; r->count-=n; return n; }
long ring_find(const ring_t *r,uint8_t v){ for(size_t i=0;i<r->count;i++) if(r->buf[(r->head+i)%r->cap]==v) return (long)i; return -1; }
