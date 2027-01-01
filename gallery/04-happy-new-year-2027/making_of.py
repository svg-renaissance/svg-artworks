"""Re-edit of eight saved states. All displayed snippets come from that step's .py file.
Pillow lays out a silent 1080p film and FFmpeg muxes it as H.264. Run from project root.
"""
import io,json,math,sys,subprocess,re
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np
STEPS=[
 ('星空に奥行きを描く','A FIELD OF STARS',110,114,
  '星の位置を少しずつ変えながら、斜めの帯に多くの星を集めます。',(520,816,1020)),
 ('地図を球体に映す','MAPPING THE EARTH',130,135,
  '海岸線の緯度と経度を、丸い地球の上の位置に変換します。',(960,762,1030)),
 ('雲を巻き、夜を灯す','CLOUDS AND CITY LIGHTS',190,196,
  '渦を作って雲の形を崩し、夜側には都市の位置に沿って光を置きます。',(975,731,905)),
 ('花火の軌道を描く','TRACING A SHELL',260,266,
  '火花が飛ぶ角度と速さに差をつけ、金色の菊の骨組みを描きます。',(403,332,917)),
 ('火の粉と残光を重ねる','THE AFTERGLOW',355,360,
  '同じ軌道に小さな粒を散らし、ひと粒ずつ光のにじみを重ねます。',(391,336,824)),
 ('空いっぱいに咲かせる','ORCHESTRATING THE SKY',387,393,
  '同心円に広がる輪と、尾を引く柳。大きさと色を変えて配置します。',(1493,349,1238)),
 ('新年の言葉を刻む','LETTERS INTO PATHS',465,471,
  '文字の輪郭を曲線に変えて、どの端末でも同じ字形で読めるように。',(960,285,1060)),
 ('最後の光を添える','THE FINAL SPARKS',481,488,
  '左右から金と銀の光を走らせ、地球の縁に夜明けの光を添えます。',(768,790,1092))]
gold='#FFD28C'; pearl='#FFF9EF'; blue='#A6C3E3'; sky='#8DD8ED'
fontfile={'m':'dm/DMMono_400Regular.ttf','j':'noto/CelebrationJP.otf','e':'jost/Jost_400Regular.ttf','b':'bodoni/BodoniModa_400Regular.ttf'}
@lru_cache(None)
def font(n,s):
    return ImageFont.truetype('data/'+fontfile[n],s)
def label(d,p,st,ff,size,color,anchor='lm'):
    d.text(p,st,fill=color,font=font(ff,size),anchor=anchor)
fps=24
def ease(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def part(s):
    return Path('stages')/('%02d'%s)
@lru_cache(None)
def picture(s):
    return Image.open(part(s).with_suffix('.png')).convert('RGB')
def extract(s):
    h,eng,l,r,cap,focus=STEPS[s-1]
    rows=part(s).with_suffix('.py').read_text(encoding='utf-8').splitlines()
    return [(i,rows[i-1]) for i in range(l,r+1)]
def intro():
    im=picture(8).crop((0,0,680,796)).resize((962,1126),Image.Resampling.LANCZOS).crop((0,0,962,1080))
    backdrop=Image.new('RGB',(1920,1080),'#05091a')
    mask=np.broadcast_to(np.minimum(np.arange(962)*255/353,255).astype('uint8'),(1080,962))
    backdrop.paste(im,(958,0),Image.fromarray(mask))
    d=ImageDraw.Draw(backdrop)
    label(d,(103,115),'S V G   R E N A I S S A N C E      /      2 0 2 7','e',29,gold)
    d.line((103,169,923,169),'#536076',2)
    label(d,(94,343),'祝福の地球','j',116,pearl)
    label(d,(99,491),'A Celebration of Earth','b',76,gold)
    label(d,(103,671),'Python と SVG で描く、地球と花火。','j',43,pearl)
    label(d,(103,816),'制作時に保存したコードと描画結果から','j',35,blue)
    label(d,(103,877),'全８工程を再構成した映像です。','j',35,blue)
    label(d,(103,997),'MAKING OF    /    08 SAVED STAGES    /    NO GENERATIVE IMAGERY','m',22,gold)
    return backdrop
def layout(s):
    h,eng,l,r,cap,focus=STEPS[s-1]
    image=Image.new('RGB',(1920,1080),'#070C1B')
    d=ImageDraw.Draw(image)
    label(d,(66,64),'SVG  RENAISSANCE     /     A CELEBRATION OF EARTH','e',26,blue)
    label(d,(1858,64),'PYTHON   +   SVG      /      2027','m',23,gold,'rm')
    d.line((65,107,1857,107),'#38445D',2)
    label(d,(62,180),'%02d'%s,'b',82,gold)
    label(d,(211,176),h,'j',57,pearl)
    label(d,(1856,177),eng,'e',29,gold,'rm')
    d.rectangle((65,252,785,837),'#0D1629')
    label(d,(95,292),f'{s:02}.py    /    L{l}–{r}','m',25,sky)
    label(d,(757,291),'コード抜粋','j',22,blue,'rm')
    d.line((92,328,755,328),'#2C3C58',2)
    rows=extract(s)
    # Exact lines incl. indentation, wrapped only for typesetting.
    def folded(n):
        ans=[]
        for no,a in rows:
            while len(a)>n:
                cut=max(a.rfind(',',0,n),a.rfind(' ',0,n),a.rfind('+',0,n))+1
                if cut<n*.44:cut=n
                ans.append((no,a[:cut]))
                no=0;a=a[cut:]
            ans.append((no,a))
        return ans
    for size in range(24,17,-1):
        tw=font('m',size).getlength("x")
        show=folded(int(609/tw))
        if len(show)*(size+14)<=455:break
    lead=min(52,449//len(show))
    yy=355+lead//2
    marks=[]
    for no,line in show:
        if no:
            label(d,(143,yy),str(no),'m',20,'#7F91AB','rm')
            marks.append(yy)
        x=162
        for bit in re.findall(r"""'[^']*'|"[^"]*"|[a-zA-Z_]+|[0-9.]+|.""",line):
            c=pearl
            if bit in ('in','for','def','return','if','else'):c='#ED9EC5'
            if bit[0] in ('"',"'"):c='#9CECD5'
            if bit[0] in '0123456789.':c=gold
            if bit in ['rng','exp','grad','sin','cos','haze','fire','emboss','point','lettering','project']:c=sky
            label(d,(round(x),yy),bit,'m',size,c)
            x+=tw*len(bit)
        yy+=lead
    assert yy-lead//2<=832
    label(d,(960,926),cap,'j',38,pearl,'mm')
    assert d.textlength(cap,font=font('j',38))<1810
    for i in range(8):
        x=66+225*i
        d.rectangle((x,1016,x+211,1020),gold if i<s-1 else '#2F3F5D')
    return image,marks
def slide(s):
    page,marks=layout(s)
    x,y,w=STEPS[s-1][-1]
    size=(1040,585)
    base=picture(s).resize(size,Image.Resampling.LANCZOS)
    before=picture(s-1).resize(size,Image.Resampling.LANCZOS) if s>1 else Image.new('RGB',size,'#020413')
    for i in range(fps*6):
        t=i/fps; im=page.copy()
        if t<1.3:
            partim=Image.blend(before,base,ease((t-.14)/1.1))
        else:
            k=ease((t-1.65)/2.45)
            if k>0:
                w1=1920-(1920-w)*k;h1=w1*9/16
                left=max(0,min(1920-w1,960+(x-960)*k-w1/2))
                top=max(0,min(1080-h1,540+(y-540)*k-h1/2))
                partim=picture(s).resize(size,Image.Resampling.BICUBIC,(left,top,min(1920,left+w1),min(1080,top+h1)))
            else:partim=base
        im.paste(partim,(817,252))
        draw=ImageDraw.Draw(im)
        z=marks[min(int(len(marks)*t/5.4),len(marks)-1)]
        draw.rectangle((81,z-14,86,z+14),gold)
        xx=66+225*(s-1)
        draw.rectangle((xx,1016,xx+round(211*t/6),1020),gold)
        yield im
def main():
    if '--proof' in sys.argv:
        Path('preview').mkdir(exist_ok=True)
        intro().save('preview/00.png')
        for s in range(1,9):
            a=layout(s)[0]
            a.paste(picture(s).resize((1040,585)),(817,252))
            a.save('preview/%02d.png'%s)
        return
    p=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(fps),'-i','-','-an','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Earth_2027_MakingOf.mp4'],stdin=subprocess.PIPE)
    def put(im,repeat=1):
        data=im.tobytes()
        for _ in range(repeat):p.stdin.write(data)
    prev=intro()
    put(prev,4*fps)
    for s in range(1,9):
        print('Chapter',s,flush=True)
        for i,img in enumerate(slide(s)):
            put(Image.blend(prev,img,ease(i/8)) if i<8 else img)
        prev=img
    for i in range(fps):
        put(Image.blend(prev,picture(8),ease(i/fps)))
    put(picture(8),fps*6)
    p.stdin.close()
    if p.wait():raise RuntimeError('encoder error')
if __name__=='__main__':main()

