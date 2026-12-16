#!/usr/bin/env python3
"""实用英语后期包装管线：挖空态→揭示态→汇总卡（竖屏1080x1920）。

用法: python3 packaging_pipeline.py [背景图] [输出mp4]
默认背景图为同目录 mia_teacher_ref.png（GitHub仓库权威形象图），
默认输出到当前目录 packaging_test.mp4。正式组装时复用
subtitle_overlay / summary_overlay 函数，时序换成 ASR 实测值。
依赖: Pillow、ffmpeg、中文字体（可用环境变量 PKG_FONT 指定字体路径）。
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess, os, sys, tempfile

W, H = 1080, 1920
YELLOW = (255, 217, 59, 255)
WHITE = (255, 255, 255, 255)
FONT = os.environ.get("PKG_FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
HERE = os.path.dirname(os.path.abspath(__file__))
BG_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "mia_teacher_ref.png")
OUT_PATH = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.getcwd(), "packaging_test.mp4")
TMP = tempfile.mkdtemp(prefix="pkgtest-")

def font(sz): return ImageFont.truetype(FONT, sz, index=2)  # SC

def text_w(d, s, f): return d.textbbox((0, 0), s, font=f)[2]

def draw_centered(d, parts, y, f, stroke=6):
    """parts: [(text, color, underline)] 居中一行"""
    total = sum(text_w(d, t, f) for t, _, _ in parts)
    x = (W - total) // 2
    for t, c, ul in parts:
        d.text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        w = text_w(d, t, f)
        if ul:
            d.line([(x, y + f.size + 14), (x + w, y + f.size + 14)], fill=YELLOW, width=7)
        x += w

def subtitle_overlay(en_parts, zh_parts, title=None):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    if title:
        draw_centered(d, [(title, YELLOW, False)], 90, font(64))
    draw_centered(d, en_parts, H - 480, font(58))
    draw_centered(d, zh_parts, H - 370, font(54))
    return img

SENTENCES = [
    ("I take the ", "strawberries", " out of the fridge.", "我从冰箱里拿出", "草莓", "。"),
    ("I rinse them in a ", "colander", ".", "我把它们放在", "漏勺", "里冲洗。"),
    ("I shake off the water.", None, "", "我把水甩掉。", None, ""),
    ("Now I open the ", "yogurt", ".", "现在我打开", "酸奶", "。"),
    ("I spoon the yogurt into a ", "glass", ".", "我把酸奶舀进", "玻璃杯", "里。"),
    ("I put the strawberries on top.", None, "", "我把草莓放在上面。", None, ""),
    ("I drizzle ", "honey", " over them.", "我在上面淋一点", "蜂蜜", "。"),
    ("I eat it with a ", "spoon", ".", "我用", "勺子", "吃。"),
]

def summary_overlay(bg):
    img = bg.filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([50, 300, W - 50, H - 260], radius=40, fill=(20, 24, 32, 215))
    draw_centered(d, [("今天学会的句子", YELLOW, False)], 360, font(60), stroke=0)
    y = 490
    for pre, kw, post, zpre, zkw, zpost in SENTENCES:
        # 英文行（过长则缩小字号）
        sz = 40
        while sz > 26:
            f = font(sz)
            parts = [(pre, WHITE, False)] + ([(kw, YELLOW, True)] if kw else []) + [(post, WHITE, False)]
            if sum(text_w(d, t, f) for t, _, _ in parts) <= W - 170: break
            sz -= 2
        total = sum(text_w(d, t, f) for t, _, _ in parts); x = 95
        for t, c, ul in parts:
            d.text((x, y), t, font=f, fill=c)
            if ul: d.line([(x, y + sz + 8), (x + text_w(d, t, f), y + sz + 8)], fill=YELLOW, width=5)
            x += text_w(d, t, f)
        zparts = [(zpre, (200, 210, 225, 255), False)] + ([(zkw, YELLOW, False)] if zkw else []) + [(zpost, (200, 210, 225, 255), False)]
        x = 95
        for t, c, _ in zparts:
            d.text((x, y + 58), t, font=font(36), fill=c); x += text_w(d, t, font(36))
        y += 140
    return img

# 背景：米娅定妆图裁 9:16
bg = Image.open(BG_PATH).convert("RGB")
bg = bg.resize((W, int(W * bg.height / bg.width))).crop((0, 0, W, H))
bg.save(f"{TMP}/bg.png")

cloze = subtitle_overlay(
    [("I take the ", WHITE, False), ("______", YELLOW, False), (" out of the fridge.", WHITE, False)],
    [("我从冰箱里拿出", WHITE, False), ("草莓", YELLOW, False), ("。", WHITE, False)],
    title="实用英语 · 厨房篇")
reveal = subtitle_overlay(
    [("I take the ", WHITE, False), ("strawberries", YELLOW, True), (" out of the fridge.", WHITE, False)],
    [("我从冰箱里拿出", WHITE, False), ("草莓", YELLOW, False), ("。", WHITE, False)],
    title="实用英语 · 厨房篇")
cloze.save(f"{TMP}/cloze.png"); reveal.save(f"{TMP}/reveal.png")
summary_overlay(bg).save(f"{TMP}/summary.png")

out = OUT_PATH
cmd = ["ffmpeg", "-y", "-loop", "1", "-t", "9.5", "-i", f"{TMP}/bg.png",
       "-loop", "1", "-t", "9.5", "-i", f"{TMP}/cloze.png",
       "-loop", "1", "-t", "9.5", "-i", f"{TMP}/reveal.png",
       "-loop", "1", "-t", "9.5", "-i", f"{TMP}/summary.png",
       "-filter_complex",
       "[0][1]overlay=enable='between(t,0,3)'[a];"
       "[a][2]overlay=enable='between(t,3,6)'[b];"
       "[b][3]overlay=enable='between(t,6,9.5)',format=yuv420p[v]",
       "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "20", out]
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.returncode, out if r.returncode == 0 else r.stderr[-800:])
for t, name in [(1.5, "f_cloze"), (4.5, "f_reveal"), (7.5, "f_summary")]:
    subprocess.run(["ffmpeg", "-y", "-ss", str(t), "-i", out, "-frames:v", "1",
                    f"{TMP}/{name}.png"], capture_output=True)
print("frames done")
