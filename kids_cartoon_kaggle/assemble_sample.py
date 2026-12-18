#!/usr/bin/env python3
"""实用英语样片组装：8段视频 + ASR时序 -> 1080x1920成片（挖空/揭示字幕+汇总卡）。

用法: python3 assemble_sample.py manifest.json 输出.mp4
manifest: {"segments":[{"file":路径,"trim_start":0,"trim_end":null,
  "speech_start":ASR首词起始(相对原段),"keyword_start":ASR关键词起始或null}, ...共8段]}
时序必须来自ASR词时间戳，禁用RMS。字幕自动缩字号防溢出（句1揭示态58号实测1131px>1080）。
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
YELLOW, WHITE = (255,217,59,255), (255,255,255,255)
FONT = os.environ.get("PKG_FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
def font(sz): return ImageFont.truetype(FONT, sz, index=2)

SENTENCES = [
    ("I take the ","strawberries"," out of the fridge.","我从冰箱里拿出","草莓","。"),
    ("I rinse them in a ","colander",".","我把它们放在","漏勺","里冲洗。"),
    ("I shake off the water.",None,"","我把水甩掉。",None,""),
    ("Now I open the ","yogurt",".","现在我打开","酸奶","。"),
    ("I spoon the yogurt into a ","glass",".","我把酸奶舀进","玻璃杯","里。"),
    ("I put the strawberries on top.",None,"","我把草莓放在上面。",None,""),
    ("I drizzle ","honey"," over them.","我在上面淋一点","蜂蜜","。"),
    ("I eat it with a ","spoon",".","我用","勺子","吃。"),
]

def tw(d,s,f): return d.textbbox((0,0),s,font=f)[2]
def fit(d,parts,start=58,maxw=980):
    sz=start
    while sz>30 and sum(tw(d,t,font(sz)) for t,_,_ in parts)>maxw: sz-=2
    return font(sz)
def centered(d,parts,y,f,stroke=6):
    x=(W-sum(tw(d,t,f) for t,_,_ in parts))//2
    for t,c,ul in parts:
        d.text((x,y),t,font=f,fill=c,stroke_width=stroke,stroke_fill=(0,0,0,255))
        w=tw(d,t,f)
        if ul: d.line([(x,y+f.size+14),(x+w,y+f.size+14)],fill=YELLOW,width=7)
        x+=w

def overlay(i,state,title=False):
    pre,kw,post,zpre,zkw,zpost=SENTENCES[i]
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    if title: centered(d,[("实用英语 · 厨房篇",YELLOW,False)],90,font(64))
    if kw and state=="cloze":
        en=[(pre,WHITE,False),("______",YELLOW,False),(post,WHITE,False)]
    elif kw:
        en=[(pre,WHITE,False),(kw,YELLOW,True),(post,WHITE,False)]
    else:
        en=[(pre,WHITE,False)]
    zh=[(zpre,WHITE,False)]+([(zkw,YELLOW,False)] if zkw else [])+([(zpost,WHITE,False)] if zpost else [])
    centered(d,en,H-480,fit(d,en)); centered(d,zh,H-370,fit(d,zh,54))
    return img

def summary(bg_path):
    bg=Image.open(bg_path).convert("RGB").resize((W,H))
    img=bg.filter(ImageFilter.GaussianBlur(28)).convert("RGBA"); d=ImageDraw.Draw(img)
    d.rounded_rectangle([50,300,W-50,H-260],radius=40,fill=(20,24,32,215))
    centered(d,[("今天学会的句子",YELLOW,False)],360,font(60),stroke=0)
    y=490
    for pre,kw,post,zpre,zkw,zpost in SENTENCES:
        parts=[(pre,WHITE,False)]+([(kw,YELLOW,True)] if kw else [])+([(post,WHITE,False)] if post else [])
        f=fit(d,parts,40,W-190); x=95
        for t,c,ul in parts:
            d.text((x,y),t,font=f,fill=c); w=tw(d,t,f)
            if ul: d.line([(x,y+f.size+8),(x+w,y+f.size+8)],fill=YELLOW,width=5)
            x+=w
        zp=[(zpre,(200,210,225,255),False)]+([(zkw,YELLOW,False)] if zkw else [])+([(zpost,(200,210,225,255),False)] if zpost else [])
        x=95
        for t,c,_ in zp:
            d.text((x,y+58),t,font=font(36),fill=c); x+=tw(d,t,font(36))
        y+=140
    return img

def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: raise SystemExit(f"FAILED {' '.join(cmd[:6])}...\n{r.stderr[-1200:]}")

def main():
    man=json.load(open(sys.argv[1])); out=sys.argv[2]
    segs=man["segments"]; assert len(segs)==8, f"need 8 segments, got {len(segs)}"
    tmp=tempfile.mkdtemp(prefix="assemble-"); parts=[]
    for i,s in enumerate(segs):
        ts=s.get("trim_start",0) or 0; te=s.get("trim_end")
        dur=(te-ts) if te else float(subprocess.check_output(
            ["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",s["file"]]))-ts
        kw=s.get("keyword_start"); sp=s.get("speech_start",0)
        # overlays: (png, start, end) relative to trimmed segment
        ovs=[]
        if SENTENCES[i][1]:
            assert kw is not None, f"segment {i+1} missing keyword_start (ASR)"
            k=max(0.0,kw-ts); a=max(0.0,sp-ts-0.10)
            p=f"{tmp}/s{i}_cloze.png"; overlay(i,"cloze",title=(i==0)).save(p); ovs.append((p,a,k))
            p=f"{tmp}/s{i}_reveal.png"; overlay(i,"reveal",title=(i==0)).save(p); ovs.append((p,k,dur))
        else:
            p=f"{tmp}/s{i}_full.png"; overlay(i,"full").save(p)
            ovs.append((p,max(0.0,sp-ts-0.10),dur))
        inputs=["-ss",str(ts),"-t",str(dur),"-i",s["file"]]
        for p,_,_ in ovs: inputs+=["-loop","1","-t",str(dur),"-i",p]
        # scale to cover 1080x1920, crop slightly top-biased to keep face/hands
        fc="[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,fps=30,setsar=1[base]"
        cur="base"
        for j,(p,a,b) in enumerate(ovs):
            fc+=f";[{cur}][{j+1}:v]overlay=enable='between(t,{a:.3f},{b:.3f})'[o{j}]"; cur=f"o{j}"
        part=f"{tmp}/part{i}.mp4"; parts.append(part)
        run(["ffmpeg","-y",*inputs,"-filter_complex",fc,"-map",f"[{cur}]","-map","0:a",
             "-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-ar","48000","-ac","2",
             "-shortest",part])
        print(f"segment {i+1}: {dur:.2f}s overlays={[(round(a,2),round(b,2)) for _,a,b in ovs]}")
    # summary card from last segment's last frame
    last=f"{tmp}/last.png"
    run(["ffmpeg","-y","-sseof","-0.2","-i",parts[-1],"-frames:v","1",last])
    spng=f"{tmp}/summary.png"; summary(last).save(spng)
    spart=f"{tmp}/summary.mp4"; parts.append(spart)
    run(["ffmpeg","-y","-loop","1","-t","3.5","-i",spng,"-f","lavfi","-t","3.5",
         "-i","anullsrc=r=48000:cl=stereo","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",
         "-r","30","-c:a","aac","-shortest",spart])
    lst=f"{tmp}/list.txt"; open(lst,"w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",out])
    print("OK",out)

if __name__=="__main__": main()
