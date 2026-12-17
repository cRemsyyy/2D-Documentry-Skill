from PIL import Image, ImageDraw, ImageFont
import os, math

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "images")
os.makedirs(OUT, exist_ok=True)
FONTS = "/data/user/0/ai.antigem/files/home/projects/docu-engine/true-crime-documentry-skill-build/entire-history-studio/assets/fonts"
REG = ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.otf"), 25)
MID = ImageFont.truetype(os.path.join(FONTS, "Inter-SemiBold.otf"), 34)
BIG = ImageFont.truetype(os.path.join(FONTS, "Inter-ExtraBold.otf"), 58)
MONO = ImageFont.truetype(os.path.join(FONTS, "IBMPlexMono-Medium.ttf"), 23)
HAND = ImageFont.truetype(os.path.join(FONTS, "PatrickHand-Regular.ttf"), 30)

BG = "#111620"
PANEL = "#1B2433"
INK = "#111111"
PAPER = "#F4F1EA"
TEAL = "#4A6B6E"
WOOD = "#6E4726"
SLATE = "#2C3E50"
ACCENT = "#8FD23F"
RED = "#C33631"
WHITE = "#F7F7F2"
MUTED = "#A9B6C7"


def base(w, h, title, sub):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    d.text((60, 34), title, font=BIG, fill=WHITE)
    d.text((62, 106), sub, font=REG, fill=MUTED)
    return im, d


def arrow(d, x1, y1, x2, y2, color=ACCENT):
    d.line((x1, y1, x2, y2), fill=color, width=5)
    ang = math.atan2(y2 - y1, x2 - x1)
    for a in (ang + 2.6, ang - 2.6):
        d.line((x2, y2, x2 + 18 * math.cos(a), y2 + 18 * math.sin(a)), fill=color, width=5)


def gates():
    im, d = base(1600, 640, "FIVE STEPS • SEVEN GATES", "Stop. Show the work. Wait. Then spend money or render time.")
    steps = [
        ("1", "TITLES", "10+ ideas\nA: news (5)\nB: evergreen"),
        ("2", "LENGTH", "1/3/5/10/12\n+ Fast /\nStandard / Calm"),
        ("3", "SCRIPT", "Sources,\nword count,\n[card] markup"),
        ("4", "VOICE", "You record\nMP3 / WAV\n-> timings.json"),
        ("5", "VIDEO", "Sheet -> beats\n-> stills ->\nMP4"),
    ]
    x0, y, bw, bh, gap = 55, 190, 285, 280, 20
    for i, (n, t, b) in enumerate(steps):
        x = x0 + i * (bw + gap)
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=18, fill=PANEL, outline=TEAL, width=3)
        d.ellipse((x + 16, y + 16, x + 60, y + 60), fill=ACCENT)
        d.text((x + 28, y + 20), n, font=REG, fill=BG)
        d.text((x + 18, y + 78), t, font=MID, fill=WHITE)
        for j, line in enumerate(b.split("\n")):
            d.text((x + 18, y + 140 + j * 30), line, font=REG, fill=MUTED)
        if i < 4:
            arrow(d, x + bw + 2, y + 140, x + bw + gap - 2, y + 140)
        d.rounded_rectangle((x + 18, y + bh - 58, x + 155, y + bh - 18), radius=10, fill=RED)
        d.text((x + 34, y + bh - 52), "GATE", font=REG, fill=WHITE)
    d.text((62, 535), "Gates: pick title -> pick length/pace -> approve script -> upload voice -> approve sheet -> approve beats -> choose render place", font=MONO, fill=ACCENT)
    im.save(os.path.join(OUT, "gates.png"))


def stack():
    im, d = base(1600, 620, "BUILT FROM CODE, NOT PROMPTS", "Every frame is generated. No AI images, no stock footage, no screenshots.")
    items = [
        ("SCRIPT.md", "sourced facts,\nshort sentences"),
        ("timings.json", "sentence + word\nlanding points"),
        ("beats.json", "one row per shot:\nset, prop, camera"),
        ("REMOTION", "layered SVG sets,\n2D cut-out cast"),
        ("THREE.JS", "max 2 showpiece\n3D shots per film"),
        ("MP4", "1920x1080\n30 fps, H.264"),
    ]
    x0, y, bw, bh, gap = 45, 190, 235, 260, 15
    for i, (t, b) in enumerate(items):
        x = x0 + i * (bw + gap)
        color = ACCENT if i in (0, 5) else TEAL
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=16, fill=PANEL, outline=color, width=3)
        d.text((x + 16, y + 22), t, font=MID, fill=WHITE if i in (0, 5) else ACCENT)
        for j, line in enumerate(b.split("\n")):
            d.text((x + 16, y + 92 + j * 32), line, font=REG, fill=MUTED)
        if i < 5:
            arrow(d, x + bw, y + 130, x + bw + gap, y + 130)
    d.text((62, 530), "useCurrentFrame() drives everything. Fixed seeds make re-renders identical. Fonts are embedded.", font=MONO, fill=ACCENT)
    im.save(os.path.join(OUT, "stack.png"))


def style_frame():
    im, d = base(1600, 900, "THE HOUSE STYLE", "Flat lit layered set. Round-head cut-outs. One accent colour. Camera rarely still.")
    # back wall + floor
    d.rectangle((60, 170, 1540, 610), fill="#D8D2C2")
    d.rectangle((60, 610, 1540, 820), fill=WOOD)
    d.line((60, 610, 1540, 610), fill=INK, width=4)
    # wall panels
    for x in range(120, 1520, 180):
        d.line((x, 170, x, 610), fill="#B7B1A2", width=2)
    # window with view
    d.rectangle((1080, 230, 1420, 500), fill="#7FA9B8", outline=INK, width=6)
    d.polygon([(1090, 490), (1220, 320), (1300, 490)], fill="#5C7C57")
    d.line((1250, 230, 1250, 500), fill=INK, width=5)
    # light pool + diagonal bands
    d.ellipse((520, 560, 1000, 700), fill="#E8DCA8")
    for i in range(3):
        d.polygon([(1080 + i * 100, 500), (1140 + i * 100, 500), (900 + i * 100, 760), (840 + i * 100, 760)], fill="#F3E7B8")
    # shelf + hero object
    d.rectangle((300, 470, 520, 490), fill=SLATE, outline=INK, width=3)
    d.rounded_rectangle((360, 350, 470, 470), radius=12, fill=ACCENT, outline=INK, width=4)
    d.ellipse((335, 330, 495, 490), outline=ACCENT, width=6)
    # two cut-out characters
    def figure(cx, cy, coat, face):
        d.ellipse((cx - 62, cy - 150, cx + 62, cy - 26), fill=face, outline=INK, width=4)
        d.ellipse((cx - 30, cy - 105, cx - 16, cy - 91), fill=INK)
        d.ellipse((cx + 16, cy - 105, cx + 30, cy - 91), fill=INK)
        d.arc((cx - 22, cy - 80, cx + 22, cy - 55), 15, 165, fill=INK, width=3)
        d.ellipse((cx - 55, cy - 20, cx + 55, cy + 130), fill=coat, outline=INK, width=4)
        d.line((cx - 30, cy + 125, cx - 40, cy + 230), fill=INK, width=6)
        d.line((cx + 30, cy + 125, cx + 40, cy + 230), fill=INK, width=6)
        d.line((cx - 45, cy + 20, cx - 105, cy + 80), fill=INK, width=5)
        d.line((cx + 45, cy + 20, cx + 95, cy - 10), fill=INK, width=5)
    figure(700, 430, TEAL, "#E8C3A0")
    figure(900, 430, SLATE, "#C98E68")
    # in-world sign
    d.rectangle((120, 250, 330, 320), fill=PAPER, outline=INK, width=4)
    d.text((145, 268), "FLOOR 12", font=REG, fill=INK)
    # vignette frame
    d.rectangle((60, 170, 1540, 820), outline="#000000", width=18)
    d.text((62, 846), "Accent #8FD23F on hero object only • 4.5 px outline at 1080p • vignette on every frame", font=MONO, fill=ACCENT)
    im.save(os.path.join(OUT, "style.png"))


def rig():
    im, d = base(1600, 820, "ONE RIG, MANY OUTFITS", "Head circle, egg torso, thin arm lines, two leg strokes. Four views. Six faces.")
    cx, cy = 430, 420
    d.ellipse((cx - 110, cy - 250, cx + 110, cy - 30), fill="#E8C3A0", outline=INK, width=5)
    d.ellipse((cx - 45, cy - 170, cx - 25, cy - 150), fill=INK)
    d.ellipse((cx + 25, cy - 170, cx + 45, cy - 150), fill=INK)
    d.arc((cx - 35, cy - 135, cx + 35, cy - 100), 10, 170, fill=INK, width=4)
    d.ellipse((cx - 100, cy - 15, cx + 100, cy + 200), fill=TEAL, outline=INK, width=5)
    d.line((cx - 50, cy + 195, cx - 65, cy + 330), fill=INK, width=8)
    d.line((cx + 50, cy + 195, cx + 65, cy + 330), fill=INK, width=8)
    d.line((cx - 85, cy + 40, cx - 160, cy + 130), fill=INK, width=6)
    d.line((cx + 85, cy + 40, cx + 150, cy - 20), fill=INK, width=6)
    # labels
    for x, y, label in [(560, 210, "HEAD: circle, shade crescent, rim"), (560, 300, "EYES: solid ovals, brows float"), (560, 390, "TORSO: egg + 3 clothing layers"), (560, 480, "ARMS: line + mitten hand"), (560, 570, "LEGS: 2 strokes, 22-25% height")]:
        d.line((x - 20, y + 12, 500, y + 12), fill=ACCENT, width=3)
        d.text((x, y), label, font=REG, fill=WHITE)
    # views
    d.text((900, 190), "VIEWS", font=MID, fill=ACCENT)
    for i, name in enumerate(["FRONT", "3/4", "SIDE", "BACK"]):
        x = 900 + i * 165
        d.rounded_rectangle((x, 250, x + 140, 470), radius=12, fill=PANEL, outline=TEAL, width=3)
        d.ellipse((x + 42, 290, x + 98, 346), fill="#E8C3A0", outline=INK, width=3)
        d.ellipse((x + 25, 350, x + 115, 440), fill=TEAL, outline=INK, width=3)
        d.text((x + 20, 490), name, font=REG, fill=MUTED)
    d.text((900, 570), "FACES: neutral • happy • surprised • thinking • concerned • angry • deadpan • panic", font=REG, fill=WHITE)
    d.text((900, 620), "Change expression at least once per skit line.", font=REG, fill=MUTED)
    d.text((62, 770), "Clearance: 1 body width from walls • 1.2 body widths between cast • check by calculation before render", font=MONO, fill=ACCENT)
    im.save(os.path.join(OUT, "rig.png"))


def camera():
    im, d = base(1600, 700, "CAMERA: RARELY STILL, ALWAYS LEVEL", "One continuous move per beat. Cuts land on words. No stop-and-go.")
    moves = [("PUSH-IN", "45%"), ("PAN / TILT", "20%"), ("3D SHOWPIECE", "15-20%"), ("PULL-OUT", "5%"), ("STILL", "10%")]
    for i, (name, pct) in enumerate(moves):
        x = 60 + i * 300
        d.rounded_rectangle((x, 180, x + 270, 350), radius=16, fill=PANEL, outline=TEAL, width=3)
        d.text((x + 20, 205), name, font=MID, fill=WHITE)
        d.text((x + 20, 270), pct, font=BIG, fill=ACCENT)
    d.text((62, 400), "FAST PACE", font=MID, fill=WHITE)
    d.text((62, 450), "27-40 cuts/min in the first 30s, then 20-22. Average shot 2.3-2.9s. Holds over 5s contain 2 events.", font=REG, fill=MUTED)
    d.text((62, 510), "THREE TIMINGS", font=MID, fill=WHITE)
    d.text((62, 560), "creep • creep + punch on the key word • settle in the first third", font=REG, fill=MUTED)
    d.text((62, 620), "Approved angles: over-the-shoulder • POV • two-shot profile • hero low • back reveal • high-wide • through-frame • ground-level • object hero", font=MONO, fill=ACCENT)
    im.save(os.path.join(OUT, "camera.png"))


gates()
stack()
style_frame()
rig()
camera()
print("images done")
