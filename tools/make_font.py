# Turns a font into numbers for font.coal. Needs Pillow: python3 tools/make_font.py > font.coal
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/adwaita-sans-fonts/AdwaitaSans-Regular.ttf"
chars=[chr(c) for c in range(32,127)]+["\u00d7"]
alpha=[];starts=[];lefts=[];tops=[];wides=[];highs=[];steps=[]
for size,weight in ((17,450),(14,420),(22,680)):
    f=ImageFont.truetype(F,size)
    axes=f.get_variation_axes()
    f.set_variation_by_axes([weight if b"eight" in a["name"] else min(a["maximum"],max(a["minimum"],size)) for a in axes])
    for c in chars:
        x0,y0,x1,y1=f.getbbox(c,anchor="ls"); w,h=max(0,x1-x0),max(0,y1-y0)
        starts.append(len(alpha))
        if w and h:
            im=Image.new("L",(w,h),0); ImageDraw.Draw(im).text((-x0,-y0),c,font=f,fill=255,anchor="ls"); alpha+=im.tobytes()
        # lefts and tops can be below zero, so 64 is their middle
        lefts.append(x0+64);tops.append(y0+64);wides.append(w);highs.append(h);steps.append(round(f.getlength(c)*64))
print("// Made by tools/make_font.py from Adwaita Sans (SIL Open Font License 1.1), three sizes of 96 letters each.")
def out(n,t,l):
    print(f"{n}:{t} = [")
    for i in range(0,len(l),24): print("    "+", ".join(map(str,l[i:i+24]))+("," if i+24<len(l) else ""))
    print("]")
for n,t,l in (("starts","u32",starts),("lefts","u8",lefts),("tops","u8",tops),("wides","u8",wides),("highs","u8",highs),("steps","u16",steps),("alpha","u8",alpha)): out(n,t,l)
