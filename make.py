import subprocess, os, glob, json
from PIL import Image, ImageDraw, ImageFont
D=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(D,"build")
FF=glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))[0]
W,H=1080,1920
FB=r"C:\Windows\Fonts\malgunbd.ttf"; FR=r"C:\Windows\Fonts\malgun.ttf"
scenes=json.load(open(os.path.join(D,os.environ.get("SCRIPT","script.json")),encoding="utf-8"))
def wrap(dr,t,f,mw):
    out=[]
    for para in t.split("\n"):
        line=""
        for wd in para.split(" "):
            t=(line+" "+wd).strip()
            if line and dr.textlength(t,font=f)>mw: out.append(line); line=wd
            else: line=t
        out.append(line)
    return out
def slide(i,s):
    top,bot=[tuple(int(s["bg"][k:k+2],16) for k in (j,j+2,j+4)) for j in (0,6)]
    im=Image.new("RGB",(W,H)); dr=ImageDraw.Draw(im)
    for y in range(H):
        r=y/H; dr.line([(0,y),(W,y)],fill=tuple(int(top[c]*(1-r)+bot[c]*r) for c in range(3)))
    fb=ImageFont.truetype(FB,s.get("size",110)); fs=ImageFont.truetype(FR,52); fe=ImageFont.truetype(r"C:\Windows\Fonts\seguiemj.ttf",220)
    dr.text((W/2,520),s["emoji"],font=fe,anchor="mm",embedded_color=True)
    lines=wrap(dr,s["title"],fb,W-140); y=820
    for l in lines:
        dr.text((W/2+4,y+4),l,font=fb,anchor="ma",fill=(0,0,0)); dr.text((W/2,y),l,font=fb,anchor="ma",fill=(255,255,255)); y+=fb.size+30
    y+=40
    for l in wrap(dr,s.get("sub",""),fs,W-160):
        dr.text((W/2,y),l,font=fs,anchor="ma",fill=(230,230,230)); y+=72
    dr.text((W/2,H-140),"코딩 몰라도 AI 빌더",font=fs,anchor="mm",fill=(255,220,120))
    p=os.path.join(B,f"s{i}.png"); im.save(p); return p
def tts(i,text):
    w=os.path.join(B,f"s{i}.wav"); t=os.path.join(B,f"s{i}.txt"); open(t,"w",encoding="utf-8").write(text)
    ps=f"Add-Type -AssemblyName System.Speech;$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;$s.SelectVoice('Microsoft Heami Desktop');$s.Rate=1;$s.SetOutputToWaveFile('{w}');$s.Speak([IO.File]::ReadAllText('{t}',[Text.Encoding]::UTF8));$s.Dispose()"
    subprocess.run(["powershell","-NoProfile","-Command",ps],check=True); return w
parts=[]
for i,s in enumerate(scenes):
    img=slide(i,s); wav=tts(i,s["say"]); mp=os.path.join(B,f"s{i}.mp4")
    subprocess.run([FF,"-y","-loglevel","error","-loop","1","-i",img,"-i",wav,"-af","apad=pad_dur=0.35",
      "-vf",f"scale=1188:2112,zoompan=z='min(zoom+0.0006,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,format=yuv420p",
      "-c:v","libx264","-preset","medium","-c:a","aac","-ar","44100","-shortest",mp],check=True); parts.append(mp)
lst=os.path.join(B,"list.txt"); open(lst,"w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
out=os.path.join(D,os.environ.get("OUT","쇼츠-AI3개-부하직원.mp4"))
subprocess.run([FF,"-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-c","copy",out],check=True); print(out)
