import struct, sys
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
n=0
for tag, lvl, p, ho, po in H.records(secs[0]):
    if tag == H.T_LIST_HEADER:
        n+=1
        if n<=4 or n>26:
            print(len(p), p.hex())
        if n>30: break
