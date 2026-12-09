import struct, sys
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
for tag, lvl, p, ho, po in H.records(secs[0]):
    if tag == H.T_TABLE:
        print(len(p), p.hex())
