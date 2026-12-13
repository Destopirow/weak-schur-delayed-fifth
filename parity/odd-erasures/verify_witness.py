#!/usr/bin/env python3
from pathlib import Path
w=Path(__file__).with_name('witness-104-e1.txt').read_text().strip()
assert len(w)==104 and set(w)<=set('-01234') and w[0]=='-' and w.count('-')==1
assert set(w[::2])-{'-'}=={'0','1'} and {'0','1'}<=set(w[1::2])
def good(w):
    return all('-' in {w[i-1],w[j-1],w[i+j-1]} or len({w[i-1],w[j-1],w[i+j-1]})>1
               for i in range(1,len(w)+1) for j in range(i+1,len(w)-i+1))
assert good(w)
assert [c for c in '01234' if good(c+w[1:])]==list('234')
print('WITNESS_104_VERIFIED')
