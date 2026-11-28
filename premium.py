"""Premium kardiologiya istoriya slaydi: python3 premium.py spec.json out.jpg"""
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts")
F=lambda n,s: ImageFont.truetype(os.path.join(D,n+".ttf"),s)
W,H=1080,1920
NAVY1,NAVY2=(6,18,38),(14,38,72); GOLD=(201,164,92); GOLD_L=(228,201,140)
WHITE=(255,255,255); SOFT=(206,214,228); GRAPH=(46,56,72); GRAPH2=(28,38,56)
def bg():
    im=Image.new("RGB",(W,H),NAVY1); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; c=tuple(int(NAVY2[i]*(1-t)+NAVY1[i]*t) for i in range(3)); d.line([(0,y),(W,y)],fill=c)
    glow=Image.new("L",(W,H),0); g=ImageDraw.Draw(glow); g.ellipse((W-620,-260,W+260,620),fill=70)
    glow=glow.filter(ImageFilter.GaussianBlur(160)); im.paste((40,80,140),(0,0),glow)
    d=ImageDraw.Draw(im)
    for x in range(60,W,60):
        for y in range(60,int(H*0.36),60): d.point((x,y),fill=(40,62,98))
    return im
def wrap(d,text,font,maxw):
    out=[];line=""
    for w in text.split():
        t=(line+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    if line: out.append(line)
    return out
def ecg(d,y,x0=80,x1=1000,color=GOLD,w=4):
    m=(x0+x1)//2
    p=[(x0,y),(m-160,y),(m-130,y-22),(m-100,y),(m-60,y),(m-35,y-110),(m-5,y+70),(m+20,y),(m+90,y),(m+130,y-30),(m+170,y),(x1,y)]
    d.line(p,fill=color,width=w,joint="curve")
ROOT=os.path.dirname(os.path.abspath(__file__))
def place_photo(im,ph):
    """ph: {file, cx, cy, w (manba kengligi px), h (ekrandagi balandlik)} — yuz o'zgartirilmaydi, faqat kesiladi."""
    src=Image.open(os.path.join(ROOT,ph["file"])).convert("RGB")
    PH=ph.get("h",1000); sw=ph["w"]; sh=int(sw*PH/W)
    x0=max(0,min(src.width-sw,int(ph["cx"]-sw/2))); y0=max(0,min(src.height-sh,int(ph["cy"]-sh/2)))
    crop=src.crop((x0,y0,x0+sw,y0+sh)).resize((W,PH),Image.LANCZOS)
    mask=Image.new("L",(W,PH),255); md=ImageDraw.Draw(mask); start=PH-460
    for y in range(start,PH): md.line([(0,y),(W,y)],fill=int(255*(1-((y-start)/(PH-start))**1.3)))
    im.paste(crop,(0,0),mask)
    top=Image.new("L",(W,PH),0); td=ImageDraw.Draw(top)
    for y in range(0,240): td.line([(0,y),(W,y)],fill=int(170*(1-y/240)))
    im.paste(Image.new("RGB",(W,PH),NAVY1),(0,0),top)
    return PH
def render(spec,out):
    global W,H
    W,H=spec.get("size",[1080,1920])
    im=bg(); d=ImageDraw.Draw(im); X=80; MW=W-2*X
    # top label + slide indicator
    d.text((X,120),spec["label"],font=F("Inter_600SemiBold",30),fill=GOLD)
    if spec.get("slide"): d.text((W-X,120),spec["slide"],font=F("Inter_500Medium",30),fill=SOFT,anchor="ra")
    d.line((X,172,X+120,172),fill=GOLD,width=3)
    y=230
    if spec.get("photo"):
        PH=place_photo(im,spec["photo"]); d=ImageDraw.Draw(im)
        fl=F("Inter_600SemiBold",28); tw=d.textlength(spec["label"],font=fl)
        ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.rounded_rectangle((X-24,100,X+tw+24,156),radius=28,fill=NAVY1+(215,),outline=GOLD+(255,),width=2)
        im.paste(Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB")); d=ImageDraw.Draw(im)
        d.text((X,128),spec["label"],font=fl,fill=GOLD_L,anchor="lm")
        if spec.get("slide"): d.text((W-X,128),spec["slide"],font=F("Inter_500Medium",30),fill=WHITE,anchor="rm")
        y=PH-170; spec.setdefault("ecg",False); spec.setdefault("title_size",76)
    ft=F("Montserrat_800ExtraBold",spec.get("title_size",86))
    for l in wrap(d,spec["title"],ft,MW): d.text((X,y),l,font=ft,fill=WHITE); y+=int(ft.size*1.15)
    if spec.get("subtitle"):
        y+=24; fs=F("Inter_400Regular",38)
        for l in wrap(d,spec["subtitle"],fs,MW): d.text((X,y),l,font=fs,fill=SOFT); y+=52
    y+=50
    if spec.get("ecg",True): ecg(d,y+105); y+=190
    if spec.get("zones"):
        fl=F("Inter_600SemiBold",40); fv=F("Montserrat_700Bold",50)
        styles=[(GRAPH2,WHITE,(120,200,170)),(GRAPH2,GOLD_L,GOLD),(GRAPH2,WHITE,(214,92,92))]
        for i,(name,val) in enumerate(spec["zones"]):
            bgc,tc,ac=styles[i%3]; h=136
            d.rounded_rectangle((X,y,W-X,y+h),radius=28,fill=bgc,outline=(60,76,102),width=2)
            d.rounded_rectangle((X,y,X+14,y+h),radius=7,fill=ac)
            d.text((X+50,y+h//2),name,font=fl,fill=SOFT,anchor="lm")
            d.text((W-X-40,y+h//2),val,font=fv,fill=tc,anchor="rm")
            y+=h+22
    if spec.get("steps"):
        fs=F("Inter_500Medium",40); fn=F("Montserrat_700Bold",40)
        for i,s in enumerate(spec["steps"],1):
            lines=wrap(d,s,fs,MW-170); h=max(110,len(lines)*54+46)
            d.rounded_rectangle((X,y,W-X,y+h),radius=26,fill=GRAPH2,outline=(60,76,102),width=2)
            d.ellipse((X+30,y+h//2-36,X+102,y+h//2+36),outline=GOLD,width=3)
            d.text((X+66,y+h//2),str(i),font=fn,fill=GOLD,anchor="mm")
            ty=y+(h-len(lines)*54)//2
            for l in lines: d.text((X+130,ty),l,font=fs,fill=WHITE); ty+=54
            y+=h+22
    if spec.get("bullets"):
        fs=F("Inter_500Medium",42)
        for s in spec["bullets"]:
            lines=wrap(d,s,fs,MW-60)
            d.rectangle((X,y+20,X+18,y+24),fill=GOLD)
            for l in lines: d.text((X+50,y),l,font=fs,fill=WHITE); y+=58
            y+=24
    if spec.get("statement"):
        fs=F("Montserrat_700Bold",spec.get("statement_size",58))
        for l in wrap(d,spec["statement"],fs,MW): d.text((X,y),l,font=fs,fill=GOLD_L); y+=int(fs.size*1.25)
        y+=20
    if spec.get("small"):
        fs=F("Inter_400Regular",34)
        for s_ in spec["small"]:
            d.rectangle((X,y+16,X+10,y+26),fill=GOLD)
            for l in wrap(d,s_,fs,MW-40): d.text((X+30,y),l,font=fs,fill=SOFT); y+=46
            y+=18
    y+=30
    if spec.get("conclusion"):
        fc=F("Inter_600SemiBold",40); lines=wrap(d,spec["conclusion"],fc,MW-50)
        d.line((X,y,X,y+len(lines)*56-8),fill=GOLD,width=5)
        for l in lines: d.text((X+36,y),l,font=fc,fill=GOLD_L); y+=56
        y+=40
    if spec.get("cta"):
        fc=F("Montserrat_700Bold",42); lines=wrap(d,spec["cta"],fc,MW-100); h=len(lines)*58+64
        top=max(y,H-300-h)
        d.rounded_rectangle((X,top,W-X,top+h),radius=h//2 if len(lines)==1 else 40,fill=GOLD)
        ty=top+32
        for l in lines: d.text((W//2,ty),l,font=fc,fill=NAVY1,anchor="ma"); ty+=58
    d.line((X,H-190,W-X,H-190),fill=(50,68,96),width=2)
    d.text((X,H-160),"@mashhurkardiolog",font=F("Montserrat_700Bold",36),fill=WHITE)
    d.text((W-X,H-156),"КАРДИОЛОГ",font=F("Inter_600SemiBold",28),fill=GOLD,anchor="ra")
    if spec.get("source"):
        fsrc=F("Inter_400Regular",26)
        for i,l in enumerate(wrap(d,spec["source"],fsrc,MW)[:2]): d.text((X,H-100+i*34),l,font=fsrc,fill=(140,154,178))
    im.save(out,quality=90,optimize=True)
if __name__=="__main__": render(json.load(open(sys.argv[1])),sys.argv[2])
