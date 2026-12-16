#include <stddef.h>
#include <stdint.h>
size_t cobs_encode(const uint8_t*s,size_t n,uint8_t*d,size_t cap){ if(!cap)return 0; size_t c=0,o=1; uint8_t k=1; int open=1;
 for(size_t i=0;i<n;i++){ if(!open){ if(o>=cap)return 0; c=o++; k=1; open=1; } if(s[i]){ if(o>=cap)return 0; d[o++]=s[i]; if(++k==0xFF){ d[c]=k; open=0; } } else { d[c]=k; if(o>=cap)return 0; c=o++; k=1; } }
 if(open)d[c]=k; return o; }
long cobs_decode(const uint8_t*s,size_t n,uint8_t*d,size_t cap){ if(!n)return -1; size_t i=0,o=0; while(i<n){ uint8_t k=s[i++]; if(!k||(size_t)(k-1)>n-i)return -1; for(int j=1;j<k;j++){ if(!s[i]||o>=cap)return -1; d[o++]=s[i++]; } if(k!=0xFF&&i<n){ if(o>=cap)return -1; d[o++]=0; } } return (long)o; }
