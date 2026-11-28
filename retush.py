"""Yengil retush (<=15%) va fon almashtirish. Yuz geometriyasi o'zgarmaydi.
python3 retush.py retush in.jpg out.jpg      — teri tonini tekislash, yaltirashni kamaytirish, rang/tiniqlik
python3 retush.py fon in.jpg out.jpg navy|bej — odamni asl piksellar bilan yangi fonga qo'yish"""
import sys, cv2, numpy as np
from PIL import Image
def skin_mask(img):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    fc=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    faces=fc.detectMultiScale(g,1.1,6,minSize=(150,150))
    reg=np.zeros(g.shape,np.uint8)
    for (x,y,w,h) in faces:
        cv2.ellipse(reg,(x+w//2,y+int(h*0.62)),(int(w*0.75),int(h*1.1)),0,0,360,255,-1)
    ycc=cv2.cvtColor(img,cv2.COLOR_BGR2YCrCb)
    sk=cv2.inRange(ycc,(40,135,85),(255,180,135))
    m=cv2.bitwise_and(sk,reg)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    # ko'z, qosh, lab chegaralari silliqlanmasin: kuchli qirralarni chiqarib tashlash
    edges=cv2.Canny(g,40,110); edges=cv2.dilate(edges,np.ones((3,3),np.uint8))
    m=cv2.bitwise_and(m,cv2.bitwise_not(edges))
    return cv2.GaussianBlur(m,(0,0),6).astype(np.float32)/255.0, faces
def retush(src,dst,strength=0.35):
    img=cv2.imread(src); m,faces=skin_mask(img); m3=m[...,None]
    smooth=cv2.bilateralFilter(img,9,35,7)
    out=img*(1-strength*m3)+smooth*(strength*m3)
    lab=cv2.cvtColor(out.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]; hi=np.clip((L-205)/50,0,1)*m      # yaltirash
    lab[...,0]=L-hi*12
    out=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    blur=cv2.GaussianBlur(out,(0,0),1.2); out=out+0.25*(out-blur)  # yengil tiniqlik
    out=np.clip(out,0,255).astype(np.uint8); cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,95])
    d=np.abs(out.astype(int)-img.astype(int)).mean(axis=2)
    for (x,y,w,h) in faces: print(f"yuz: o'rtacha piksel farqi {d[y:y+h,x:x+w].mean():.2f}/255 ({d[y:y+h,x:x+w].mean()/2.55:.1f}%)")
def fon(src,dst,style):
    from rembg import remove, new_session
    im=Image.open(src).convert("RGB")
    cut=remove(im,session=new_session("u2net_human_seg"),post_process_mask=True)
    a=np.array(cut)[...,3].astype(np.uint8)
    a=cv2.erode(a,np.ones((5,5),np.uint8),iterations=1)
    a=cv2.GaussianBlur(a,(0,0),1.6).astype(np.float32)/255.0
    W,H=im.size; yy,xx=np.mgrid[0:H,0:W]
    if style=="navy":
        c1,c2=np.array([14,38,72]),np.array([6,18,38])
        t=(yy/H)[...,None]; bg=c1*(1-t)+c2*t
        r=np.sqrt(((xx-W*0.5)/(W*0.6))**2+((yy-H*0.32)/(H*0.5))**2); glow=np.clip(1-r,0,1)[...,None]
        bg=bg+glow*np.array([40,62,98])*0.9
    else:
        c1,c2=np.array([238,230,218]),np.array([214,202,186])
        t=(yy/H)[...,None]; bg=c1*(1-t)+c2*t
        r=np.sqrt(((xx-W*0.55)/(W*0.7))**2+((yy-H*0.3)/(H*0.6))**2); bg=bg+np.clip(1-r,0,1)[...,None]*12
    fg=np.array(im).astype(np.float32); a3=a[...,None]
    # chet ranglarini tozalash (eski och fon izini kamaytirish): chet zonasida rangni ichki qo'shni piksellardan olish
    inner=cv2.erode((a>0.98).astype(np.uint8),np.ones((3,3),np.uint8))
    band=((a>0.02)&(a<0.98)).astype(np.float32)
    k=np.ones((15,15),np.float32)
    num=cv2.filter2D(fg*inner[...,None],-1,k); den=cv2.filter2D(inner.astype(np.float32),-1,k)[...,None]
    inner_col=num/np.maximum(den,1e-3)
    fg=np.where((band>0)[...,None]&(den>0.5),inner_col,fg)
    out=fg*a3+bg*(1-a3)
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(dst,quality=95)
if __name__=="__main__":
    {"retush":lambda:retush(sys.argv[2],sys.argv[3]),"fon":lambda:fon(sys.argv[2],sys.argv[3],sys.argv[4])}[sys.argv[1]]()
