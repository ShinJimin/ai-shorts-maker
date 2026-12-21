"""영상 지시문·대본 JSON을 옵시디언 노트로 변환 (다시 돌려도 덮어쓰기)."""
import json, glob, os, re, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = r"D:\AI 작업 공간\Obsidian\유튜브 채널 계획"

def note(d, src):
    L = [f"# {d.get('title','(제목 없음)')}", "", f"- 분야: {d.get('category','')}  ·  맡길 곳: {d.get('target','')}",
         f"- 첫 2초 자막: {d.get('hook','')}", f"- 원본: `{os.path.relpath(src, HERE)}`"]
    if d.get("music"): L.append(f"- 배경음악: {d['music']}")
    L += ["", "| # | 초 | 자막 | 내레이션 |", "|---|---|---|---|"]
    for i, s in enumerate(d.get("scenes", []), 1):
        L.append(f"| {i} | {s.get('seconds','')} | {s.get('caption','')} | {s.get('narration', s.get('say',''))} |")
    L += ["", "## 영상 지시문 (Pickle·Codex에 붙여 넣기)", ""]
    for i, s in enumerate(d.get("scenes", []), 1):
        L += [f"**장면 {i}**", "```", s.get("prompt", ""), "```"]
    if d.get("description"): L += ["", "## 설명란", d["description"]]
    if d.get("hashtags"): L += ["", " ".join(d["hashtags"])]
    return "\n".join(L) + "\n"

def slides(items, title, src):
    L = [f"# {title}", "", f"- 원본: `{os.path.relpath(src, HERE)}`", "", "| # | 화면 글씨 | 내레이션 |", "|---|---|---|"]
    for i, s in enumerate(items, 1):
        L.append(f"| {i} | {s['title'].replace(chr(10),' ')} | {s['say']} |")
    return "\n".join(L) + "\n"

out = os.path.join(VAULT, "영상 지시문")
for d in sorted(glob.glob(os.path.join(HERE, "prompts", "*"))):
    cat = os.path.basename(d); od = os.path.join(out, cat); os.makedirs(od, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        open(os.path.join(od, os.path.basename(f)[:-5] + ".md"), "w", encoding="utf-8").write(note(json.load(open(f, encoding="utf-8")), f))
    if os.path.exists(os.path.join(d, "00-목록.md")): shutil.copy(os.path.join(d, "00-목록.md"), od)
sd = os.path.join(VAULT, "슬라이드 쇼츠 대본"); os.makedirs(sd, exist_ok=True)
for f, t in [("script.json", "01 AI 3개를 부하직원처럼"), ("script-duet.json", "02 AI 말 그대로 믿으면 안 되는 이유 (듀엣)")]:
    open(os.path.join(sd, t + ".md"), "w", encoding="utf-8").write(slides(json.load(open(os.path.join(HERE, f), encoding="utf-8")), t, os.path.join(HERE, f)))
for f in sorted(glob.glob(os.path.join(HERE, "scripts", "*.json"))):
    t = os.path.basename(f)[:-5]
    open(os.path.join(sd, t + ".md"), "w", encoding="utf-8").write(slides(json.load(open(f, encoding="utf-8")), t, f))
rs = os.path.join(HERE, "research")
if os.path.isdir(rs):
    os.makedirs(os.path.join(VAULT, "조사"), exist_ok=True)
    for f in glob.glob(os.path.join(rs, "*.md")): shutil.copy(f, os.path.join(VAULT, "조사"))
print("ok")
