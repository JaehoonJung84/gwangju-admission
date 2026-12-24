import fitz
d = fitz.open(r"C:\projects\mtgwork\w1230\out.pdf")
for i, p in enumerate(d):
    p.get_pixmap(dpi=100).save(r"C:\projects\mtgwork\w1230\pg%d.png" % (i+1))
print(len(d))
