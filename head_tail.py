#!/usr/bin/env python3
"""head_tail - Head and tail combined. Zero deps."""
import sys
def main():
    n=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].lstrip('-').isdigit() else 10
    files=[a for a in sys.argv[1:] if not a.lstrip('-').isdigit()]
    src=open(files[0]) if files else sys.stdin
    lines=src.readlines()
    if '--tail' in sys.argv:
        for l in lines[-n:]:print(l,end='')
    elif '--both' in sys.argv:
        for l in lines[:n]:print(l,end='')
        if len(lines)>2*n:print(f'\n... ({len(lines)-2*n} lines omitted) ...\n')
        for l in lines[-n:]:print(l,end='')
    else:
        for l in lines[:n]:print(l,end='')
if __name__=='__main__':main()
