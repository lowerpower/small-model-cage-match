def parse_csv(text,delimiter=","):
    out=[]; i=0; n=len(text)
    while i<n:
        rec=[]
        while True:
            if i<n and text[i]=='"':
                i+=1; b=[]
                while True:
                    if i>=n: raise ValueError
                    if text[i]=='"':
                        if i+1<n and text[i+1]=='"': b.append('"'); i+=2; continue
                        i+=1; break
                    b.append(text[i]); i+=1
                if i<n and text[i] not in (delimiter,"\r","\n"): raise ValueError
                rec.append("".join(b))
            else:
                j=i
                while j<n and text[j] not in (delimiter,"\r","\n"):
                    if text[j]=='"': raise ValueError
                    j+=1
                rec.append(text[i:j]); i=j
            if i<n and text[i]==delimiter: i+=1; continue
            if text[i:i+2]=="\r\n": i+=2
            elif i<n: i+=1
            break
        out.append(rec)
    return out
