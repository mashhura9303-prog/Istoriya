import sys, json
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
spec=json.load(open(sys.argv[1]))
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
top,bot=(120,10,25),(40,4,12)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
# heart
import math
cx,cy,k=W//2,250,9
hp=[(cx+k*16*math.sin(t)**3, cy-k*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in [i*2*math.pi/400 for i in range(400)]]
d.polygon(hp,fill=(230,40,60))
# ecg line
pts=[(80,500),(380,500),(410,470),(440,500),(490,500),(520,420),(555,570),(590,500),(1000,500)]
d.line(pts,fill=(255,255,255),width=6,joint="curve")
def wrap(text,font,maxw):
    out=[];line=""
    for w in text.split():
        t=(line+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    if line: out.append(line)
    return out
y=640
f=ImageFont.truetype(B,74)
for l in wrap(spec["title"],f,940):
    d.text((W//2,y),l,font=f,fill=(255,255,255),anchor="ma"); y+=92
y+=40
fb=ImageFont.truetype(R,48)
for item in spec["items"]:
    lines=wrap(item,fb,860)
    d.ellipse((75,y+14,99,y+38),fill=(255,90,100))
    for l in lines:
        d.text((125,y),l,font=fb,fill=(245,235,235)); y+=62
    y+=22
y+=30
fw=ImageFont.truetype(B,50)
lines=wrap(spec["alert"],fw,880)
h=len(lines)*66+60
d.rounded_rectangle((60,y,W-60,y+h),radius=30,fill=(255,200,40))
yy=y+30
for l in lines:
    d.text((W//2,yy),l,font=fw,fill=(60,5,15),anchor="ma"); yy+=66
fs=ImageFont.truetype(B,44)
d.text((W//2,H-170),spec.get("footer","@mashhurkardiolog"),font=fs,fill=(255,255,255),anchor="ma")
im.save(sys.argv[2],quality=80,optimize=True)
