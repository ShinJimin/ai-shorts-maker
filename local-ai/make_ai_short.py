"""구형 그래픽카드(GTX 1650 4GB)용: 장면 설명 -> AI 사진 -> 움직이는 쇼츠 영상.
사용: python make_ai_short.py scenes.json 결과.mp4
scenes.json: [{"prompt":"영어 장면 설명","seconds":3}, ...]"""
import os, sys, json, glob, subprocess
os.environ.setdefault("HF_HOME", r"D:\AI 작업 공간\models")
import torch
from diffusers import AutoPipelineForText2Image

HERE = os.path.dirname(os.path.abspath(__file__))
FF = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))[0]
W, H = 1080, 1920

def load():
    # GTX 16xx는 fp16에서 검은 그림 문제 -> fp32. 4GB라 메모리 절약 기능을 켬
    pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
    pipe.enable_attention_slicing()
    pipe.enable_vae_slicing()
    try:
        pipe.to("cuda")
    except torch.OutOfMemoryError:
        pipe.enable_model_cpu_offload()
    return pipe

def main(scene_file, out):
    scenes = json.load(open(scene_file, encoding="utf-8"))
    work = os.path.join(HERE, "build", os.path.splitext(os.path.basename(out))[0])
    os.makedirs(work, exist_ok=True)
    pipe = load()
    clips = []
    for i, s in enumerate(scenes):
        img = os.path.join(work, f"{i:02d}.png")
        if not os.path.exists(img):
            g = torch.Generator("cpu").manual_seed(s.get("seed", 1000 + i))
            pic = pipe(s["prompt"] + ", photorealistic, cinematic lighting, high detail",
                       negative_prompt="text, watermark, blurry, deformed",
                       width=512, height=896, num_inference_steps=s.get("steps", 4),
                       guidance_scale=0.0, generator=g).images[0]
            pic.save(img)
            print("사진", i + 1, "/", len(scenes), flush=True)
        sec = s.get("seconds", 3); n = int(sec * 30)
        # 장면마다 확대/좌우 이동을 번갈아 적용
        moves = ["z='1+0.15*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'",
                 "z='1.15':x='(iw-iw/zoom)*on/{n}':y='ih/2-(ih/zoom/2)'",
                 "z='1.15-0.15*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"]
        mv = moves[i % 3].format(n=n)
        clip = os.path.join(work, f"{i:02d}.mp4")
        subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-i", img, "-vf",
                        f"scale=2160:3840,zoompan={mv}:d={n}:s={W}x{H}:fps=30,format=yuv420p",
                        "-frames:v", str(n), "-c:v", "libx264", clip], check=True)
        clips.append((clip, sec))
    # 장면 사이를 0.5초 부드럽게 겹치기
    args = [FF, "-y", "-loglevel", "error"]
    for c, _ in clips: args += ["-i", c]
    f, last, t = [], "[0:v]", 0
    for k in range(1, len(clips)):
        t += clips[k - 1][1] - 0.5
        f.append(f"{last}[{k}:v]xfade=transition=fade:duration=0.5:offset={t:.2f}[v{k}]"); last = f"[v{k}]"
    if f: args += ["-filter_complex", ";".join(f), "-map", last]
    args += ["-c:v", "libx264", "-pix_fmt", "yuv420p", out]
    subprocess.run(args, check=True)
    print("완성:", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
