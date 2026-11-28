"""Premium video Story: python3 video.py spec.json out.mp4  (spec yo'llari spec fayliga nisbatan)"""
import sys, json, os, subprocess, math
from PIL import Image, ImageDraw
import premium as P
W,H,FPS=1080,1920,25
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def appear(t,t0,dur=0.5): return ease((t-t0)/dur)
def text_block(d,im,x,y,lines,font,fill,a,anchor="la",lh=None):
    lh=lh or int(font.size*1.18); dy=int((1-a)*40)
    if a<=0: return y+len(lines)*lh
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
    for i,l in enumerate(lines): ld.text((x,y+dy+i*lh),l,font=font,fill=fill+(int(255*a),),anchor=anchor)
    im.alpha_composite(layer); return y+len(lines)*lh
def ecg_pts(y,progress,broken):
    x0,x1=80,1000; m=540
    p=[(x0,y),(m-260,y),(m-230,y-22),(m-200,y),(m-160,y),(m-135,y-110),(m-105,y+70),(m-80,y),(m+20,y)]
    if not broken: p+= [(m+60,y-30),(m+100,y),(x1,y)]
    else: p+= [(x1,y)]
    # cut by progress along x
    xl=x0+(x1-x0)*progress; out=[p[0]]
    for a,b in zip(p,p[1:]):
        if b[0]<=xl: out.append(b)
        else:
            if a[0]<xl: f=(xl-a[0])/max(1,b[0]-a[0]); out.append((xl,a[1]+(b[1]-a[1])*f))
            break
    return out
def photo_band(im,ph,rel):
    src=P.Image.open(os.path.join(P.ROOT,ph["file"])).convert("RGB") if "_src" not in ph else ph["_src"]
    ph["_src"]=src
    PH=ph.get("h",900); sw=int(ph["w"]*(1-0.06*min(1,rel))); sh=int(sw*PH/W)
    x0=max(0,min(src.width-sw,int(ph["cx"]-sw/2))); y0=max(0,min(src.height-sh,int(ph["cy"]-sh/2)))
    crop=src.crop((x0,y0,x0+sw,y0+sh)).resize((W,PH),Image.BILINEAR).convert("RGBA")
    mask=Image.new("L",(W,PH),255); md=ImageDraw.Draw(mask); st=PH-420
    for y in range(st,PH): md.line([(0,y),(W,y)],fill=int(255*(1-((y-st)/(PH-st))**1.3)))
    crop.putalpha(mask); im.alpha_composite(crop,(0,0))
    sh2=Image.new("RGBA",(W,260),(6,18,38,0)); sd=ImageDraw.Draw(sh2)
    for y in range(260): sd.line([(0,y),(W,y)],fill=(6,18,38,int(170*(1-y/260))))
    im.alpha_composite(sh2,(0,0)); return PH
def frame(spec,t,base):
    im=base.copy(); d=ImageDraw.Draw(im); X=80; MW=W-160
    sc=[s for s in spec["scenes"] if s["t0"]<=t<s.get("t1",999)]
    if sc:
        s=sc[0]; a=appear(t,s["t0"]); fl=P.F("Inter_600SemiBold",32); TY=300
        if s.get("photo"):
            PHh=photo_band(im,s["photo"],(t-s["t0"])/max(1,s.get("t1",t+5)-s["t0"])); d=ImageDraw.Draw(im); TY=PHh-150
        if s.get("photo") and a>0:
            tw=d.textlength(s.get("label",""),font=fl); ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
            od.rounded_rectangle((X-24,150,X+tw+24,212),radius=31,fill=P.NAVY1+(int(215*a),),outline=P.GOLD+(int(255*a),),width=2)
            im.alpha_composite(ov); text_block(d,im,X,181,[s.get("label","")],fl,P.GOLD_L,a,anchor="lm")
        else:
            text_block(d,im,X,170,[s.get("label","")],fl,P.GOLD,a)
            if a>0: d.line((X,222,X+int(120*a),222),fill=P.GOLD,width=3)
        if s["type"]=="hook":
            ft=P.F("Montserrat_800ExtraBold",92)
            y=text_block(d,im,X,TY,P.wrap(d,s["title"],ft,MW),ft,P.WHITE,a)
            prog=min(1,max(0,(t-s["t0"])/2.6)); br=t-s["t0"]>2.6
            pts=ecg_pts(y+(150 if s.get("photo") else 220),prog,s.get("broken",True) and br)
            if len(pts)>1: d.line(pts,fill=P.GOLD,width=6,joint="curve")
            if s.get("note") and t>=s["note_t"]:
                fn=P.F("Inter_600SemiBold",46); b=appear(t,s["note_t"])
                text_block(d,im,X,y+(260 if s.get("photo") else 420),P.wrap(d,s["note"],fn,MW),fn,P.GOLD_L,b,lh=62)
        elif s["type"]=="list":
            ft=P.F("Montserrat_800ExtraBold",80)
            y=text_block(d,im,X,300,P.wrap(d,s["title"],ft,MW),ft,P.WHITE,a)
            if s.get("subtitle"):
                fs=P.F("Inter_500Medium",42); y=text_block(d,im,X,y+20,[s["subtitle"]],fs,P.SOFT,a)+40
            fi=P.F("Inter_600SemiBold",46)
            for it,ti in zip(s["items"],s["item_t"]):
                b=appear(t,ti)
                if b>0:
                    layer=Image.new("RGBA",(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer); dx=int((1-b)*60)
                    ld.rounded_rectangle((X+dx,y,W-X+dx,y+120),radius=28,fill=P.GRAPH2+(int(240*b),),outline=(60,76,102,int(255*b)),width=2)
                    ld.rounded_rectangle((X+dx,y,X+dx+12,y+120),radius=6,fill=P.GOLD+(int(255*b),))
                    ld.text((X+dx+50,y+60),it,font=fi,fill=P.WHITE+(int(255*b),),anchor="lm")
                    im.alpha_composite(layer)
                y+=142
        elif s["type"]=="big":
            r=230; cx,cy=W//2,720; pulse=1+0.03*math.sin((t-s["t0"])*6)
            if a>0:
                rr=int(r*pulse*(0.6+0.4*a))
                d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=P.GOLD,width=8)
                fs_=190
                while fs_>90 and d.textlength(s["big"],font=P.F("Montserrat_800ExtraBold",fs_))>2*r*0.78: fs_-=8
                fb=P.F("Montserrat_800ExtraBold",fs_)
                text_block(d,im,cx,cy,[s["big"]],fb,P.GOLD,a,anchor="mm")
            ft=P.F("Montserrat_800ExtraBold",72)
            lines=P.wrap(d,s["title"],ft,MW); 
            for i,l in enumerate(lines): text_block(d,im,W//2,1040+i*86,[l],ft,P.WHITE,appear(t,s["t0"]+0.3),anchor="ma")
        elif s["type"]=="cta":
            ft=P.F("Montserrat_800ExtraBold",84)
            lines=P.wrap(d,s["title"],ft,MW)
            ty=TY if s.get("photo") else 560
            for i,l in enumerate(lines): text_block(d,im,W//2,ty+i*100,[l],ft,P.WHITE,a,anchor="ma")
            b=appear(t,s["t0"]+0.4); by=ty+len(lines)*100+40 if s.get("photo") else 980
            if b>0:
                d.rounded_rectangle((X+60,by,W-X-60,by+120),radius=60,fill=P.GOLD)
                d.text((W//2,by+60),s.get("button","@mashhurkardiolog"),font=P.F("Montserrat_700Bold",50),fill=P.NAVY1,anchor="mm")
    # subtitles
    for t0,t1,txt in spec["subs"]:
        if t0<=t<t1:
            fs=P.F("Inter_600SemiBold",44); lines=P.wrap(d,txt,fs,MW-80); h=len(lines)*58+44; top=1500-h//2
            layer=Image.new("RGBA",(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
            ld.rounded_rectangle((X,top,W-X,top+h),radius=30,fill=(4,10,22,200))
            for i,l in enumerate(lines): ld.text((W//2,top+22+i*58),l,font=fs,fill=(255,255,255,255),anchor="ma")
            im.alpha_composite(layer)
    d=ImageDraw.Draw(im)
    d.line((X,H-190,W-X,H-190),fill=(50,68,96),width=2)
    d.text((X,H-160),"@mashhurkardiolog",font=P.F("Montserrat_700Bold",36),fill=P.WHITE)
    d.text((W-X,H-156),spec.get("role","КАРДИОЛОГ"),font=P.F("Inter_600SemiBold",28),fill=P.GOLD,anchor="ra")
    fsrc=P.F("Inter_400Regular",26)
    for i,l in enumerate(P.wrap(d,spec["source"],fsrc,MW)[:2]): d.text((X,H-100+i*34),l,font=fsrc,fill=(140,154,178))
    return im.convert("RGB")
def main(sp,out):
    spec=json.load(open(sp)); base_dir=os.path.dirname(os.path.abspath(sp))
    audio=os.path.join(base_dir,spec["audio"])
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",audio]))+spec.get("tail",1.2)
    base=P.bg().convert("RGBA")
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
        "-filter_complex","[1:a]apad,loudnorm=I=-16:TP=-1.5[a]","-map","0:v","-map","[a]","-t",f"{dur:.2f}",
        "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
        ff.stdin.write(frame(spec,i/FPS,base).tobytes())
    ff.stdin.close(); ff.wait()
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
