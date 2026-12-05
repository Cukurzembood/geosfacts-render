# sets_ch06_10.py — long-009 "Why Do We Get Bored?", chapters 6-10.
# Look KHUSUS video 009 (deliverable.md): grey waiting room where the
# chairs stretch like taffy and the clock hands crawl; phone book the size
# of a building; vending machine that spits out a glowing lightbulb.
# Palette: SLATE GREY + SIGNAL YELLOW + DEEP PETROL BLUE + WARM PAPER
# WHITE. JANGAN pakai palette indigo/amber 051 (M_WALL/M_FLOOR) — semua
# material via C.mat berprefix chapter.
# Tiap chapter: environment + komposisi + ide visual BEDA dari chapter lain.
# Hard cuts, push-in per shot, lens 40, kamera memandang -Y (screen-right = -X).
# Tanpa subtitle, tanpa musik (SFX di post). Pop-up "!": ch6 (mink rushes
# the scary glove) dan ch8 (disgusting pictures chosen), material yellow.
# X-band: chapter N di X0=(N-1)*100; stage di X0, ilustrasi A di X0+40,
# ilustrasi B di X0+80. Semua nama objek berprefix C{NN}_.
# Frame ranges dari timings.json (source of truth): ch06 6159-7260,
# ch07 7261-8416, ch08 8417-9627, ch09 9628-10883, ch10 10884-11919.
# Shot splits di-anchor ke timestamp kata Whisper (timings.json), bukan
# sekadar estimasi proporsional — tiap batas = frame kata pertama kalimat
# berikutnya (cek: ch6 "the" 6532 / "left" 6833; ch7 "on" 7632 /
# "half" 7992; ch8 "2019" 8852 / "keep" 9380; ch9 "boredom" 10215 /
# "when" 10623; ch10 "and" 11454 / "in" 11837).
import common as C
import bpy
import math

SHOTS = [
    (6159, 6531, "ch6 stage: waiting room, bare vs enriched mink cages"),
    (6532, 6832, "ch6 illu A: 13 vs 16 mink, bare mink rush the glove !"),
    (6833, 7260, "ch6 illu B: mink lying still awake, crawling clock"),
    (7261, 7631, "ch7 stage: waiting room, dinner table with three bowls"),
    (7632, 7991, "ch7 illu A: 33 diaries + 44 people + more-food plate"),
    (7992, 8416, "ch7 illu B: fish farming vs dolphins, three labeled bowls"),
    (8417, 8851, "ch8 stage: waiting room, shock button callback"),
    (8852, 9379, "ch8 illu A: 55 students, wall of same neutral pictures"),
    (9380, 9627, "ch8 illu B: SAME vs NEW, cockroach + dirty dishes !"),
    (9628, 10214, "ch9 stage: waiting room, paper memory frames"),
    (10215, 10622, "ch9 illu A: bridge of 6 studies, grey to warm past"),
    (10623, 10883, "ch9 illu B: old songs, old summers, old friends rising"),
    (10884, 11453, "ch10 stage: waiting room, vending machine + glowing bulb"),
    (11454, 11836, "ch10 illu A: machine spits out the lightbulb, Mann Cadman 2014"),
    (11837, 11919, "ch10 illu B: 80 people split in two, 40 + 40"),
]


def _cam(ctx, a, b, locA, locB, tgt):
    ctx.cam_key(a, locA, tgt)
    ctx.cam_key(b, locB, tgt, interp="CONSTANT")


def _popup(ctx, name, body, loc, f_in, f_out, mat, size=1.8):
    o = C.text_popup(name, body, loc, mat, size=size)
    con = o.constraints.new(type="TRACK_TO")
    con.target = ctx.cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"
    ctx.pop(o, f_in, f_out)
    return o


def _mini(pfx, i, x, y, z, s, body_mat, head_mat=None, arm=None):
    """Small standing figure: legs + capsule body + round head. arm = +1/-1
    raises one arm, 0 = arms down."""
    hm = head_mat if head_mat is not None else C.M_WHITE
    C.capsule(f"{pfx}_Fig{i}LegL", (x - 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, C.M_GREY)
    C.capsule(f"{pfx}_Fig{i}LegR", (x + 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, C.M_GREY)
    C.capsule(f"{pfx}_Fig{i}Body", (x, y, z + 0.95 * s), (0, 0, 0),
              0.26 * s, 0.65 * s, body_mat)
    C.sphere(f"{pfx}_Fig{i}Head", (x, y, z + 1.85 * s),
             (0.33 * s, 0.30 * s, 0.33 * s), hm, seg=20)
    if arm:
        sx = 1 if arm > 0 else -1
        C.capsule(f"{pfx}_Fig{i}ArmUp", (x + sx * 0.45 * s, y, z + 1.45 * s),
                  (0, 0, math.radians(-sx * 55)), 0.10 * s, 0.5 * s, body_mat)


def _mink(pfx, i, x, y, z, s, fur, tilt=0, eyes=False):
    """Small mink: horizontal body + head forward (-X) + thin tail.
    tilt (deg) pitches the nose down for a lunge. eyes adds two open-eye
    dots facing the camera (+Y) — for the lying-awake shot."""
    C.capsule(f"{pfx}_Mink{i}Body", (x, y, z), (0, math.radians(90), math.radians(tilt)),
              0.22 * s, 0.55 * s, fur)
    C.sphere(f"{pfx}_Mink{i}Head", (x - 0.55 * s, y, z + 0.12 * s),
             (0.22 * s, 0.20 * s, 0.22 * s), fur, seg=16)
    C.cylinder(f"{pfx}_Mink{i}Tail", (x + 0.62 * s, y, z + 0.08 * s),
               (0, math.radians(90), math.radians(20)), 0.06 * s, 0.45 * s, fur)
    if eyes:
        for sx in (-1, 1):
            C.sphere(f"{pfx}_Mink{i}Eye{'L' if sx < 0 else 'R'}",
                     (x - 0.62 * s + sx * 0.08 * s, y + 0.20 * s, z + 0.22 * s),
                     (0.045 * s, 0.045 * s, 0.045 * s), C.M_BLACK, seg=10)


def _cage(pfx, cx, cy, w, h, frame, enriched, water, yellow, z0=0.0):
    """Wire cage: tray + top + 4 corner bars + back panel. Enriched cages
    get a water bowl, a tunnel and a chew stick inside. z0 lifts the whole
    cage (e.g. onto a table)."""
    C.box(f"{pfx}_Tray", (cx, cy, z0 + 0.08), (w / 2, 0.55, 0.08), frame)
    C.box(f"{pfx}_Top", (cx, cy, z0 + h), (w / 2, 0.55, 0.06), frame)
    for sx in (-1, 1):
        for sy in (-1, 1):
            C.cylinder(f"{pfx}_Bar{sx}_{sy}", (cx + sx * (w / 2 - 0.05), cy + sy * 0.5, z0 + h / 2),
                       (0, 0, 0), 0.04, h, frame)
    C.box(f"{pfx}_Back", (cx, cy - 0.55, z0 + h / 2), (w / 2, 0.03, h / 2), frame)
    if enriched:
        C.cylinder(f"{pfx}_Water", (cx - w * 0.28, cy, z0 + 0.22), (0, 0, 0), 0.22, 0.14, water)
        C.cylinder(f"{pfx}_Tunnel", (cx + w * 0.22, cy, z0 + 0.3), (0, math.radians(90), 0),
                   0.2, 0.7, frame)
        C.cylinder(f"{pfx}_Chew", (cx + w * 0.05, cy + 0.3, z0 + 0.35), (0, math.radians(90), 0),
                   0.05, 0.5, yellow)


def _waiting_room(X0, pfx, slate, dark, petrol, paper, yellow):
    """This video's stage: grey waiting room, taffy-stretched chairs, a
    clock with crawling hands, petrol strip + paper trim."""
    C.box(f"{pfx}_Floor", (X0, 0, -0.1), (8, 6, 0.1), dark)
    C.box(f"{pfx}_Wall", (X0, -5, 3.0), (8, 0.15, 3.0), slate)
    C.box(f"{pfx}_WallL", (X0 - 7.5, 0, 3.0), (0.15, 6, 3.0), slate)
    C.box(f"{pfx}_Strip", (X0, -4.9, 5.9), (8, 0.1, 0.1), petrol)
    C.box(f"{pfx}_Trim", (X0, -4.9, 0.25), (8, 0.08, 0.08), paper)
    # clock with crawling hands (odd angles, ~10:10 frozen mid-crawl)
    C.cylinder(f"{pfx}_Clock", (X0 - 2.8, -4.85, 4.2), (math.radians(90), 0, 0),
               0.7, 0.08, paper)
    hh = C.box(f"{pfx}_ClockHandH", (X0 - 2.8, -4.78, 4.35), (0.03, 0.22, 0.02), dark)
    hh.rotation_euler = (0, 0, math.radians(35))
    mh = C.box(f"{pfx}_ClockHandM", (X0 - 2.8, -4.78, 4.4), (0.03, 0.32, 0.02), dark)
    mh.rotation_euler = (0, 0, math.radians(-125))
    # three taffy chairs: over-long seats, leaning backs
    for j, cx in enumerate((X0 - 3.4, X0 - 1.4, X0 + 1.2)):
        C.rbox(f"{pfx}_Chair{j}Seat", (cx, -3.6, 0.5), (1.7, 0.55, 0.09), petrol, bevel=0.03)
        back = C.rbox(f"{pfx}_Chair{j}Back", (cx, -3.92, 0.95), (1.7, 0.09, 0.85), petrol, bevel=0.03)
        back.rotation_euler = (math.radians(-12), 0, 0)
        for sx in (-1, 1):
            C.cylinder(f"{pfx}_Chair{j}Leg{sx}", (cx + sx * 0.7, -3.6, 0.22),
                       (0, 0, 0), 0.04, 0.45, dark)
    C.point_light(f"{pfx}_Fill", (X0, 3.0, 5.0), 220, color=(1.0, 0.95, 0.85))


def _illu_back(X0, pfx, dark, slate, petrol, paper, yellow, warm=False):
    """Illustration void-killer: tall backdrop + floor + bright fill +
    petrol accent strip. warm=True swaps the backdrop to paper white
    (ch09 nostalgia accent)."""
    back_mat = paper if warm else slate
    C.box(f"{pfx}_Back", (X0, -2.5, 3.5), (9, 0.15, 7.0), back_mat)
    C.box(f"{pfx}_Floor", (X0, 0, -0.1), (10, 6, 0.1), dark)
    C.box(f"{pfx}_AccentStrip", (X0, -2.4, 6.6), (9, 0.08, 0.08), petrol)
    C.box(f"{pfx}_FloorStrip", (X0, 1.5, 0.05), (9, 0.08, 0.05), yellow)
    C.point_light(f"{pfx}_Fill", (X0, 4.0, 5.0), 300, color=(1.0, 0.95, 0.82))
    C.point_light(f"{pfx}_Fill2", (X0, 0, 6.0), 150, color=(1.0, 0.95, 0.82))


def _cockroach(pfx, cx, cy, cz, s, mat):
    """Cockroach mounted on a card (card plane = XZ, facing +Y): flat oval
    body, head, 6 splayed legs + 2 antennae. Must read as a roach, not a blob."""
    C.sphere(f"{pfx}_Body", (cx, cy, cz), (0.75 * s, 0.18 * s, 0.5 * s), mat, seg=20)
    C.sphere(f"{pfx}_Head", (cx - 0.75 * s, cy, cz + 0.05 * s),
             (0.28 * s, 0.16 * s, 0.25 * s), mat, seg=14)
    # legs: 3 per side, splayed in the XZ plane (angle a from +X axis)
    for k, a in enumerate((-40, -90, -140, 40, 90, 140)):
        ar = math.radians(a)
        dx, dz = math.cos(ar), math.sin(ar)
        C.cylinder(f"{pfx}_Leg{k}", (cx + dx * 0.55 * s, cy, cz + dz * 0.55 * s),
                   (0, math.radians(90 - a), 0), 0.035 * s, 0.7 * s, mat)
    for k, a in enumerate((165, 195)):
        ar = math.radians(a)
        dx, dz = math.cos(ar), math.sin(ar)
        C.cylinder(f"{pfx}_Antenna{k}", (cx - 0.95 * s + dx * 0.3 * s, cy, cz + 0.05 * s + dz * 0.3 * s),
                   (0, math.radians(90 - a), 0), 0.025 * s, 0.55 * s, mat)


def build(ctx):
    # ---- palette 009: slate grey + signal yellow + deep petrol + warm paper ----
    C06_SLATE = C.mat("C06_Slate", (0.32, 0.35, 0.38), 0.9)
    C06_DARK = C.mat("C06_SlateDark", (0.16, 0.18, 0.20), 0.9)
    C06_PETROL = C.mat("C06_Petrol", (0.05, 0.30, 0.38), 0.8)
    C06_PAPER = C.mat("C06_Paper", (0.96, 0.93, 0.85), 0.9)
    C06_YELLOW = C.mat("C06_Yellow", (1.0, 0.80, 0.05), 0.5, emit=(1.0, 0.72, 0.05), emit_strength=0.7)
    C06_MINK = C.mat("C06_Mink", (0.30, 0.24, 0.20), 0.85)
    C06_GLOVE = C.mat("C06_Glove", (0.35, 0.22, 0.12), 0.8)
    C07_SLATE = C.mat("C07_Slate", (0.32, 0.35, 0.38), 0.9)
    C07_DARK = C.mat("C07_SlateDark", (0.16, 0.18, 0.20), 0.9)
    C07_PETROL = C.mat("C07_Petrol", (0.05, 0.30, 0.38), 0.8)
    C07_PAPER = C.mat("C07_Paper", (0.96, 0.93, 0.85), 0.9)
    C07_YELLOW = C.mat("C07_Yellow", (1.0, 0.80, 0.05), 0.5, emit=(1.0, 0.72, 0.05), emit_strength=0.7)
    C07_RED = C.mat("C07_Red", (0.85, 0.15, 0.12), 0.6)
    C07_TAN = C.mat("C07_Tan", (0.85, 0.70, 0.45), 0.85)
    C08_SLATE = C.mat("C08_Slate", (0.32, 0.35, 0.38), 0.9)
    C08_DARK = C.mat("C08_SlateDark", (0.16, 0.18, 0.20), 0.9)
    C08_PETROL = C.mat("C08_Petrol", (0.05, 0.30, 0.38), 0.8)
    C08_PAPER = C.mat("C08_Paper", (0.96, 0.93, 0.85), 0.9)
    C08_YELLOW = C.mat("C08_Yellow", (1.0, 0.80, 0.05), 0.5, emit=(1.0, 0.72, 0.05), emit_strength=0.7)
    C08_NEUTRAL = C.mat("C08_Neutral", (0.55, 0.57, 0.60), 0.9)
    C08_ROACH = C.mat("C08_Roach", (0.12, 0.08, 0.05), 0.7)
    C08_GUNK = C.mat("C08_Gunk", (0.45, 0.30, 0.12), 0.9)
    C08_RED = C.mat("C08_Red", (0.90, 0.15, 0.12), 0.5, emit=(0.9, 0.12, 0.1), emit_strength=0.6)
    C09_SLATE = C.mat("C09_Slate", (0.32, 0.35, 0.38), 0.9)
    C09_DARK = C.mat("C09_SlateDark", (0.16, 0.18, 0.20), 0.9)
    C09_PETROL = C.mat("C09_Petrol", (0.05, 0.30, 0.38), 0.8)
    C09_PAPER = C.mat("C09_Paper", (0.96, 0.93, 0.85), 0.9)
    C09_YELLOW = C.mat("C09_Yellow", (1.0, 0.80, 0.05), 0.5, emit=(1.0, 0.72, 0.05), emit_strength=0.7)
    C09_WARM = C.mat("C09_Warm", (1.0, 0.88, 0.60), 0.6, emit=(1.0, 0.82, 0.45), emit_strength=1.4)
    C10_SLATE = C.mat("C10_Slate", (0.32, 0.35, 0.38), 0.9)
    C10_DARK = C.mat("C10_SlateDark", (0.16, 0.18, 0.20), 0.9)
    C10_PETROL = C.mat("C10_Petrol", (0.05, 0.30, 0.38), 0.8)
    C10_PAPER = C.mat("C10_Paper", (0.96, 0.93, 0.85), 0.9)
    C10_YELLOW = C.mat("C10_Yellow", (1.0, 0.80, 0.05), 0.5, emit=(1.0, 0.72, 0.05), emit_strength=0.7)
    C10_BULB = C.mat("C10_Bulb", (1.0, 0.85, 0.30), 0.4, emit=(1.0, 0.78, 0.15), emit_strength=2.2)

    # ================= CHAPTER 6 (x=500): THE BORED MINK =================
    X6 = 500
    _waiting_room(X6, "C06", C06_SLATE, C06_DARK, C06_PETROL, C06_PAPER, C06_YELLOW)
    # stage props: enriched cage (left table) vs bare cage (right table)
    for j, tx in enumerate((496.8, 503.2)):
        C.rbox(f"C06_Table{j}", (tx, -3.2, 0.75), (1.8, 0.9, 0.08), C06_SLATE, bevel=0.03)
        for sx in (-1, 1):
            C.cylinder(f"C06_Table{j}Leg{sx}", (tx + sx * 0.7, -3.2, 0.35),
                       (0, 0, 0), 0.04, 0.7, C06_DARK)
    _cage("C06_CageE", 496.8, -3.2, 1.5, 1.0, C06_PETROL, True, C06_PETROL, C06_YELLOW, z0=0.8)
    _cage("C06_CageB", 503.2, -3.2, 1.5, 1.0, C06_DARK, False, C06_PETROL, C06_YELLOW, z0=0.8)
    nerd6 = C.make_nerd("C06A", (X6, 0.3, 0))
    ctx.park(nerd6, 1, X6)
    ctx.park(nerd6, 6158, X6)
    ctx.standing(nerd6, 6159, X6, 0.3, 0)
    ctx.standing(nerd6, 6531, X6, 0.3, 0)
    ctx.park(nerd6, 6532, X6)
    ctx.lip(nerd6, 6159, 6531)
    C.key(nerd6["head"], "rotation_euler", 6159, (math.radians(-8), 0, 0))
    C.key(nerd6["head"], "rotation_euler", 6531, (math.radians(-8), 0, 0))
    _cam(ctx, 6159, 6531, (503.6, 11.0, 5.4), (502.9, 8.8, 4.8), (X6, -0.3, 1.8))

    # --- ch6 illu A (x=540): 13 ENRICHED vs 16 BARE mink, the rush ---
    # Enriched cage (left) holds 13 calm mink + water/tunnel/chew; bare cage
    # (right) holds 16 mink, 8 of them streaming toward the offer table in
    # the middle: scary leather glove + treats + puffs of air.
    _illu_back(540, "C06A", C06_DARK, C06_SLATE, C06_PETROL, C06_PAPER, C06_YELLOW)
    _cage("C06A_CageE", 537.4, -0.6, 3.4, 2.6, C06_PETROL, True, C06_PETROL, C06_YELLOW)
    _cage("C06A_CageB", 542.6, -0.6, 3.4, 2.6, C06_DARK, False, C06_PETROL, C06_YELLOW)
    for i in range(13):
        _mink("C06AE", i, 536.2 + (i % 7) * 0.4, -0.6 + (0.25 if i < 7 else -0.25), 0.28, 0.32, C06_MINK)
    for i in range(8):
        _mink("C06AB", i, 541.4 + (i % 4) * 0.4, -0.6 + (0.25 if i < 4 else -0.25), 0.28, 0.32, C06_MINK)
    # 8 bare-cage mink streaming toward the offer table (nose-down lunge)
    for i in range(8):
        _mink("C06AS", i, 541.6 - i * 0.22, 0.35 + i * 0.12, 0.15, 0.42, C06_MINK, tilt=-14)
    # offer table: scary leather glove standing up + treats + air puffs
    C.rbox("C06A_OfferTable", (540, 1.5, 0.7), (1.6, 0.9, 0.08), C06_SLATE, bevel=0.03)
    for sx in (-1, 1):
        C.cylinder(f"C06A_OfferLeg{sx}", (540 + sx * 0.6, 1.5, 0.35), (0, 0, 0), 0.04, 0.7, C06_DARK)
    C.box("C06A_GlovePalm", (540, 1.5, 1.15), (0.28, 0.12, 0.45), C06_GLOVE)
    for k in range(4):
        C.capsule(f"C06A_GloveFinger{k}", (539.75 + k * 0.17, 1.5, 1.55), (0, 0, 0),
                  0.06, 0.3, C06_GLOVE)
    C.capsule("C06A_GloveThumb", (540.35, 1.5, 1.15), (0, 0, math.radians(40)), 0.06, 0.3, C06_GLOVE)
    for k, (tx, ty) in enumerate(((539.5, 1.3), (539.7, 1.75), (540.1, 1.25), (540.3, 1.7), (539.9, 1.5), (540.5, 1.35))):
        C.sphere(f"C06A_Treat{k}", (tx, ty, 0.82), (0.09, 0.09, 0.09), C06_YELLOW, seg=10)
    for k, (px, pz) in enumerate(((539.3, 1.5), (540.6, 1.9), (540.0, 2.1))):
        C.sphere(f"C06A_Puff{k}", (px, 1.5, pz), (0.12, 0.12, 0.12), C06_PAPER, seg=10)
    _popup(ctx, "C06A_Lbl13", "13", (537.4, -0.6, 3.6), 6532, 6832, C06_PAPER, size=0.9)
    _popup(ctx, "C06A_Lbl16", "16", (542.6, -0.6, 3.6), 6532, 6832, C06_YELLOW, size=0.9)
    f_rush = ctx.word_frame("rushed", 6598)
    _popup(ctx, "C06A_Bang", "!", (540, 1.5, 4.6), f_rush, f_rush + 122, C06_YELLOW)
    _cam(ctx, 6532, 6832, (540, 14.5, 3.8), (540, 12.0, 3.4), (540, 0, 2.2))

    # --- ch6 illu B (x=580): lying still, awake but doing nothing ---
    # Bare-cage tray with 5 mink lying flat, eyes OPEN; one big hero mink
    # lying awake in the foreground; big crawling clock on the backdrop.
    _illu_back(580, "C06B", C06_DARK, C06_SLATE, C06_PETROL, C06_PAPER, C06_YELLOW)
    C.box("C06B_Tray", (580, -0.6, 0.12), (3.2, 0.55, 0.12), C06_DARK)
    for sx in (-1, 1):
        C.cylinder(f"C06B_Bar{sx}", (580 + sx * 3.1, -0.6, 1.3), (0, 0, 0), 0.05, 2.6, C06_DARK)
    C.box("C06B_TopBar", (580, -0.6, 2.6), (3.2, 0.05, 0.05), C06_DARK)
    for i in range(5):
        _mink("C06BL", i, 577.6 + i * 1.2, -0.6, 0.3, 0.55, C06_MINK, eyes=True)
    _mink("C06BH", 0, 579.0, 1.5, 0.25, 1.0, C06_MINK, eyes=True)
    C.cylinder("C06B_Clock", (580, -2.4, 4.6), (math.radians(90), 0, 0), 1.0, 0.08, C06_PAPER)
    chh = C.box("C06B_ClockHandH", (580, -2.32, 4.75), (0.05, 0.3, 0.03), C06_DARK)
    chh.rotation_euler = (0, 0, math.radians(40))
    cmh = C.box("C06B_ClockHandM", (580, -2.32, 4.8), (0.05, 0.45, 0.03), C06_DARK)
    cmh.rotation_euler = (0, 0, math.radians(-130))
    _cam(ctx, 6833, 7260, (580, 12.5, 2.2), (580, 10.5, 2.0), (580, 0.5, 1.2))

    # ================= CHAPTER 7 (x=600): BOREDOM MAKES YOU EAT MORE =================
    X7 = 600
    _waiting_room(X7, "C07", C07_SLATE, C07_DARK, C07_PETROL, C07_PAPER, C07_YELLOW)
    # stage prop: dinner table at the side with three mini bowls
    C.rbox("C07_Table", (603.5, -2.2, 0.78), (2.2, 1.1, 0.08), C07_SLATE, bevel=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            C.cylinder(f"C07_TableLeg{sx}_{sy}", (603.5 + sx * 0.9, -2.2 + sy * 0.4, 0.39),
                       (0, 0, 0), 0.04, 0.78, C07_DARK)
    for j, (bx, mat) in enumerate(((602.9, C07_RED), (603.5, C07_YELLOW), (604.1, C07_TAN))):
        C.cylinder(f"C07_MiniBowl{j}", (bx, -2.2, 0.9), (0, 0, 0), 0.22, 0.14, mat)
    nerd7 = C.make_nerd("C07A", (X7, 0.3, 0))
    ctx.park(nerd7, 1, X7)
    ctx.park(nerd7, 7260, X7)
    ctx.standing(nerd7, 7261, X7, 0.3, 0)
    ctx.standing(nerd7, 7631, X7, 0.3, 0)
    ctx.park(nerd7, 7632, X7)
    ctx.lip(nerd7, 7261, 7631)
    C.key(nerd7["head"], "rotation_euler", 7261, (math.radians(-8), 0, 0))
    C.key(nerd7["head"], "rotation_euler", 7631, (math.radians(-8), 0, 0))
    _cam(ctx, 7261, 7631, (596.8, 11.5, 3.2), (597.6, 9.2, 3.0), (600.5, -0.5, 1.5))

    # --- ch7 illu A (x=640): 33 DIARIES + 44 PEOPLE + the more-food plate ---
    # Left: a tall stack of 33 paper diaries. Right: 44 heads in a grid
    # (the experiment group). Foreground: one plate heaped with four mounds
    # (calories/fat/carbs/protein) and one tiny fiber sprig beside it.
    _illu_back(640, "C07A", C07_DARK, C07_SLATE, C07_PETROL, C07_PAPER, C07_YELLOW)
    for i in range(33):
        C.box(f"C07A_Diary{i}", (636.5, 0.5, 0.12 + i * 0.13),
              (0.45, 0.3, 0.06), C07_PAPER if i % 3 else C07_PETROL)
    C.box("C07A_DiaryTop", (636.5, 0.5, 0.12 + 33 * 0.13), (0.45, 0.3, 0.06), C07_YELLOW)
    for r in range(4):
        for c in range(11):
            m = C07_PAPER if (r + c) % 2 else C07_SLATE
            C.sphere(f"C07A_Head{r}_{c}", (640.8 + c * 0.55, 0.3, 0.9 + r * 0.6),
                     (0.16, 0.16, 0.16), m, seg=14)
    C.cylinder("C07A_Plate", (640, 1.6, 0.35), (0, 0, 0), 0.9, 0.08, C07_PAPER)
    for k, (mx, my, mat) in enumerate(((639.4, 1.4, C07_RED), (639.9, 1.85, C07_YELLOW),
                                       (640.5, 1.35, C07_TAN), (640.7, 1.8, C07_PETROL))):
        C.sphere(f"C07A_Mound{k}", (mx, my, 0.55), (0.35, 0.35, 0.18), mat, seg=16)
    for k in range(3):
        C.cylinder(f"C07A_Fiber{k}", (641.6, 1.9, 0.5), (0, 0, math.radians(-20 + k * 20)),
                   0.03, 0.5, C07_PAPER)
    _popup(ctx, "C07A_Lbl33", "33", (636.5, 0.5, 5.1), 7632, 7991, C07_PAPER, size=0.9)
    _popup(ctx, "C07A_Lbl44", "44", (643.5, 0.3, 3.6), 7632, 7991, C07_YELLOW, size=0.9)
    _popup(ctx, "C07A_LblMore", "MORE", (640, 1.6, 1.6), 7632, 7991, C07_YELLOW, size=0.55)
    _popup(ctx, "C07A_LblFiber", "FIBER", (641.9, 1.9, 1.0), 7632, 7991, C07_PAPER, size=0.35)
    _cam(ctx, 7632, 7991, (640, 15.5, 3.6), (640, 13.0, 3.2), (640, 0.3, 2.2))

    # --- ch7 illu B (x=680): THE DINNER TABLE, three labeled bowls ---
    # Fish-farming screen (dull grey, left) vs dolphins screen (petrol,
    # right). Bowls: cherry tomatoes nearly empty (2 left), sweets nearly
    # empty (3 left), crackers still full (6) — the bored group ate the
    # exciting food, not the crackers. A hand reaches in from the dull side.
    _illu_back(680, "C07B", C07_DARK, C07_SLATE, C07_PETROL, C07_PAPER, C07_YELLOW)
    C.rbox("C07B_Table", (680, 0.5, 0.78), (6.5, 1.3, 0.1), C07_SLATE, bevel=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            C.cylinder(f"C07B_TableLeg{sx}_{sy}", (680 + sx * 2.9, 0.5 + sy * 0.5, 0.39),
                       (0, 0, 0), 0.05, 0.78, C07_DARK)
    # TV screens behind the table
    C.box("C07B_TVFish", (677.0, -1.2, 2.2), (0.9, 0.08, 0.7), C07_DARK)
    C.box("C07B_TVFishScr", (677.0, -1.12, 2.2), (0.78, 0.03, 0.58), C07_SLATE)
    C.box("C07B_TVDol", (683.0, -1.2, 2.2), (0.9, 0.08, 0.7), C07_DARK)
    C.box("C07B_TVDolScr", (683.0, -1.12, 2.2), (0.78, 0.03, 0.58), C07_PETROL)
    _popup(ctx, "C07B_LblFish", "FISH FARMING", (677.0, -1.2, 3.15), 7992, 8416, C07_PAPER, size=0.32)
    _popup(ctx, "C07B_LblDol", "DOLPHINS", (683.0, -1.2, 3.15), 7992, 8416, C07_PAPER, size=0.4)
    # bowls
    C.cylinder("C07B_BowlTom", (677.4, 0.5, 0.95), (0, 0, 0), 0.55, 0.35, C07_PETROL)
    C.cylinder("C07B_BowlSweet", (680, 0.5, 0.95), (0, 0, 0), 0.55, 0.35, C07_PETROL)
    C.cylinder("C07B_BowlCrack", (682.6, 0.5, 0.95), (0, 0, 0), 0.55, 0.35, C07_PETROL)
    for k, (tx, ty) in enumerate(((677.2, 0.4), (677.6, 0.6))):
        C.sphere(f"C07B_Tom{k}", (tx, ty, 1.2), (0.17, 0.17, 0.17), C07_RED, seg=14)
    for k, (sx, sy) in enumerate(((679.8, 0.35), (680.1, 0.6), (680.3, 0.4))):
        C.box(f"C07B_Sweet{k}", (sx, sy, 1.18), (0.11, 0.11, 0.11), C07_YELLOW)
    for k in range(6):
        C.box(f"C07B_Crack{k}", (682.4 + (k % 3) * 0.3, 0.35 + (k // 3) * 0.3, 1.18 + (k % 2) * 0.05),
              (0.15, 0.15, 0.025), C07_TAN)
    # reaching hand from the dull (fish farming) side toward the sweets
    C.capsule("C07B_Arm", (678.2, 0.5, 1.5), (0, math.radians(90), math.radians(-25)),
              0.12, 1.1, C07_PAPER)
    C.sphere("C07B_Hand", (679.3, 0.5, 1.2), (0.16, 0.16, 0.16), C07_PAPER, seg=14)
    _popup(ctx, "C07B_LblTom", "CHERRY\nTOMATOES", (677.4, 0.5, 2.5), 7992, 8416, C07_PAPER, size=0.42)
    _popup(ctx, "C07B_LblSweet", "SWEETS", (680, 0.5, 2.5), 7992, 8416, C07_YELLOW, size=0.5)
    _popup(ctx, "C07B_LblCrack", "CRACKERS", (682.6, 0.5, 2.5), 7992, 8416, C07_PAPER, size=0.5)
    _cam(ctx, 7992, 8416, (677.0, 11.0, 3.2), (677.8, 9.0, 2.9), (680, 0.3, 1.5))

    # ================= CHAPTER 8 (x=700): ANYTHING NEW, EVEN DISGUSTING =================
    X8 = 700
    _waiting_room(X8, "C08", C08_SLATE, C08_DARK, C08_PETROL, C08_PAPER, C08_YELLOW)
    # stage props: shock-button callback on a side table + neutral picture frame
    C.rbox("C08_SideTable", (696.8, -3.0, 0.75), (1.4, 0.9, 0.08), C08_SLATE, bevel=0.03)
    C.box("C08_ButtonBox", (696.8, -3.0, 0.95), (0.35, 0.3, 0.12), C08_DARK)
    C.cylinder("C08_Button", (696.8, -3.0, 1.08), (0, 0, 0), 0.14, 0.1, C08_RED)
    C.cylinder("C08_ButtonWire", (696.8, -2.5, 0.5), (math.radians(70), 0, 0), 0.02, 1.0, C08_DARK)
    C.box("C08_Frame", (703.0, -4.85, 3.8), (0.7, 0.06, 0.9), C08_PAPER)
    C.box("C08_FramePic", (703.0, -4.78, 3.8), (0.55, 0.03, 0.75), C08_NEUTRAL)
    nerd8 = C.make_nerd("C08A", (X8, 0.3, 0))
    ctx.park(nerd8, 1, X8)
    ctx.park(nerd8, 8416, X8)
    ctx.standing(nerd8, 8417, X8, 0.3, 0)
    ctx.standing(nerd8, 8851, X8, 0.3, 0)
    ctx.park(nerd8, 8852, X8)
    ctx.lip(nerd8, 8417, 8851)
    C.key(nerd8["head"], "rotation_euler", 8417, (math.radians(-8), 0, 0))
    C.key(nerd8["head"], "rotation_euler", 8851, (math.radians(-8), 0, 0))
    _cam(ctx, 8417, 8851, (703.8, 12.5, 5.8), (703.0, 10.0, 5.2), (X8, -0.5, 1.8))

    # --- ch8 illu A (x=740): 55 STUDENTS vs the same neutral pictures ---
    # Back wall: 12 IDENTICAL neutral cards (same grey card + same plain
    # circle, again and again). Foreground: 55 student heads in 5 rows +
    # 5 full figures in front. "55" label above the crowd.
    _illu_back(740, "C08A", C08_DARK, C08_SLATE, C08_PETROL, C08_PAPER, C08_YELLOW)
    for r in range(2):
        for c in range(6):
            cx = 736.4 + c * 1.44
            cz = 2.6 + r * 1.6
            C.box(f"C08A_Card{r}_{c}", (cx, -1.5, cz), (0.62, 0.03, 0.7), C08_NEUTRAL)
            C.sphere(f"C08A_Circle{r}_{c}", (cx, -1.44, cz), (0.3, 0.05, 0.3), C08_PAPER, seg=16)
    for r in range(5):
        for c in range(11):
            m = C08_PAPER if (r + c) % 2 else C08_SLATE
            C.sphere(f"C08A_Head{r}_{c}", (735.8 + c * 0.85, 0.3, 0.7 + r * 0.4),
                     (0.16, 0.16, 0.16), m, seg=14)
    for i in range(5):
        _mini("C08AF", i, 736.5 + i * 1.7, 0.9, 0, 0.7, C08_PETROL if i % 2 else C08_PAPER)
    _popup(ctx, "C08A_Lbl55", "55", (740, 0.6, 5.3), 8852, 9379, C08_YELLOW, size=0.9)
    _cam(ctx, 8852, 9379, (740, 14.5, 4.2), (740, 12.0, 3.8), (740, 0.2, 2.6))

    # --- ch8 illu B (x=780): THE CHOICE — SAME vs NEW (disgusting) ---
    # Left card: plain grey, one plain circle = more of the same.
    # Right card: cockroach (explicit body/head/legs/antennae) on top,
    # dirty dishes (stacked plates + brown gunk + fork) below. Yellow
    # arrow points SAME -> NEW; a hand reaches for NEW; "!" on "disgusting".
    _illu_back(780, "C08B", C08_DARK, C08_SLATE, C08_PETROL, C08_PAPER, C08_YELLOW)
    C.box("C08B_CardSame", (776.5, -1.5, 2.6), (1.3, 0.03, 1.6), C08_NEUTRAL)
    C.sphere("C08B_SameCircle", (776.5, -1.44, 2.6), (0.55, 0.06, 0.55), C08_PAPER, seg=20)
    C.box("C08B_CardNew", (783.5, -1.5, 2.6), (1.3, 0.03, 1.6), C08_PAPER)
    _cockroach("C08B_Roach", 783.5, -1.42, 3.35, 0.9, C08_ROACH)
    for k, pz in enumerate((1.35, 1.55, 1.75)):
        C.cylinder(f"C08B_Plate{k}", (783.3 + (k % 2) * 0.15, -1.42, pz),
                   (math.radians(90), 0, 0), 0.5, 0.07, C08_NEUTRAL)
    for k, (gx, gz) in enumerate(((783.2, 1.8), (783.5, 1.85), (783.7, 1.75))):
        C.sphere(f"C08B_Gunk{k}", (gx, -1.38, gz), (0.12, 0.06, 0.12), C08_GUNK, seg=10)
    C.box("C08B_Fork", (784.3, -1.42, 1.55), (0.04, 0.02, 0.5), C08_SLATE)
    C.cylinder("C08B_ArrowShaft", (780, 0, 3.0), (0, math.radians(90), 0), 0.09, 2.6, C08_YELLOW)
    C.cone("C08B_ArrowHead", (781.6, 0, 3.0), (0, math.radians(90), 0), 0.3, 0.7, C08_YELLOW)
    C.capsule("C08B_Arm", (780, 0.6, 1.2), (math.radians(64), 0, 0), 0.12, 1.6, C08_PAPER)
    C.sphere("C08B_Hand", (780, -0.3, 1.9), (0.16, 0.16, 0.16), C08_PAPER, seg=14)
    _popup(ctx, "C08B_LblSame", "SAME", (776.5, -1.5, 4.6), 9380, 9627, C08_PAPER, size=0.6)
    _popup(ctx, "C08B_LblNew", "NEW", (783.5, -1.5, 4.6), 9380, 9627, C08_YELLOW, size=0.6)
    f_disg = ctx.word_frame("disgusting", 9516)
    _popup(ctx, "C08B_Bang", "!", (783.5, 0.3, 5.4), f_disg, 9627, C08_YELLOW)
    _cam(ctx, 9380, 9627, (780, 11.5, 3.2), (780, 9.5, 2.9), (780, 0, 2.6))

    # ================= CHAPTER 9 (x=800): BOREDOM REACHES BACKWARD =================
    X9 = 800
    _waiting_room(X9, "C09", C09_SLATE, C09_DARK, C09_PETROL, C09_PAPER, C09_YELLOW)
    # stage props: three warm paper memory frames on the back wall
    for j, (fx, fz) in enumerate(((798.0, 3.8), (800.5, 4.0), (802.5, 3.7))):
        C.box(f"C09_Frame{j}", (fx, -4.85, fz), (0.7, 0.06, 0.9), C09_PAPER)
        C.box(f"C09_FramePic{j}", (fx, -4.78, fz), (0.55, 0.03, 0.75), C09_WARM)
    nerd9 = C.make_nerd("C09A", (X9, 0.3, 0))
    ctx.park(nerd9, 1, X9)
    ctx.park(nerd9, 9627, X9)
    ctx.standing(nerd9, 9628, X9, 0.3, 0)
    ctx.standing(nerd9, 10214, X9, 0.3, 0)
    ctx.park(nerd9, 10215, X9)
    ctx.lip(nerd9, 9628, 10214)
    C.key(nerd9["head"], "rotation_euler", 9628, (math.radians(-8), 0, 0))
    C.key(nerd9["head"], "rotation_euler", 10214, (math.radians(-8), 0, 0))
    _cam(ctx, 9628, 10214, (796.8, 11.0, 5.0), (797.6, 8.8, 4.5), (X9, -0.3, 1.8))

    # --- ch9 illu A (x=840): THE BRIDGE OF 6 STUDIES (warm paper accent) ---
    # Six paper cards arch over a grey gap like stepping stones: a slumped
    # grey figure on the left (the boring present), a small figure walking
    # the bridge, warm glow waiting on the right (the nostalgic past).
    _illu_back(840, "C09A", C09_DARK, C09_SLATE, C09_PETROL, C09_PAPER, C09_YELLOW, warm=True)
    C.capsule("C09A_SlumpBody", (835.2, 0.3, 0.5), (0, math.radians(90), 0), 0.26, 0.65, C09_SLATE)
    C.sphere("C09A_SlumpHead", (834.6, 0.3, 0.6), (0.33, 0.30, 0.33), C09_SLATE, seg=20)
    for i in range(6):
        t = (i + 0.5) / 6
        cx = 836.2 + i * 1.52
        cz = 0.9 + 2.1 * math.sin(math.pi * t)
        card = C.box(f"C09A_Step{i}", (cx, 0, cz), (0.75, 0.45, 0.03), C09_PAPER)
        card.rotation_euler = (0, math.radians(28 * math.cos(math.pi * t)), 0)
    _mini("C09AW", 0, 840.1, 0, 3.05, 0.7, C09_YELLOW, arm=1)
    C.sphere("C09A_Glow", (844.8, -0.5, 2.2), (0.6, 0.6, 0.6), C09_WARM, seg=20)
    C.point_light("C09A_GlowLight", (844.8, 0.5, 2.6), 120, color=(1.0, 0.85, 0.55))
    _popup(ctx, "C09A_Lbl6", "6 STUDIES", (840, 0, 4.6), 10215, 10622, C09_YELLOW, size=0.55)
    _cam(ctx, 10215, 10622, (840, 14.5, 3.8), (840, 12.0, 3.4), (840, 0, 2.4))

    # --- ch9 illu B (x=880): OLD SONGS, OLD SUMMERS, OLD FRIENDS rising ---
    # Three big warm paper cards rising at different heights: a vinyl record
    # (old songs), a rayed sun (old summers), two friends arm in arm
    # (old friends). Warm paper white dominates this shot, distinct from
    # the grey of ch06-08.
    _illu_back(880, "C09B", C09_DARK, C09_SLATE, C09_PETROL, C09_PAPER, C09_YELLOW, warm=True)
    for j, (cx, cz, tilt) in enumerate(((876.5, 2.0, -4), (880, 2.6, 0), (883.5, 2.2, 4))):
        card = C.rbox(f"C09B_Card{j}", (cx, -1.2, cz), (2.3, 0.08, 3.1), C09_PAPER, bevel=0.03)
        card.rotation_euler = (0, 0, math.radians(tilt))
    C.cylinder("C09B_Record", (876.5, -1.1, 2.2), (math.radians(90), 0, 0), 0.8, 0.06, C09_DARK)
    C.cylinder("C09B_RecordLbl", (876.5, -1.05, 2.2), (math.radians(90), 0, 0), 0.3, 0.07, C09_YELLOW)
    C.sphere("C09B_Sun", (880, -1.1, 2.9), (0.7, 0.15, 0.7), C09_WARM, seg=20)
    for k in range(8):
        a = math.radians(k * 45)
        ray = C.box(f"C09B_Ray{k}", (880 + math.cos(a) * 1.05, -1.1, 2.9 + math.sin(a) * 1.05),
                    (0.06, 0.03, 0.28), C09_YELLOW)
        ray.rotation_euler = (0, -a, 0)
    _mini("C09BF", 0, 883.0, -1.0, 0.9, 0.65, C09_YELLOW, arm=1)
    _mini("C09BF", 1, 884.0, -1.0, 0.9, 0.65, C09_PETROL)
    C.point_light("C09B_WarmLight", (880, 2.0, 5.0), 150, color=(1.0, 0.88, 0.65))
    _popup(ctx, "C09B_LblSongs", "OLD SONGS", (876.5, -1.2, 4.1), 10623, 10883, C09_PETROL, size=0.4)
    _popup(ctx, "C09B_LblSummers", "OLD SUMMERS", (880, -1.2, 4.7), 10623, 10883, C09_PETROL, size=0.38)
    _popup(ctx, "C09B_LblFriends", "OLD FRIENDS", (883.5, -1.2, 4.3), 10623, 10883, C09_PETROL, size=0.4)
    _cam(ctx, 10623, 10883, (880, 13.5, 3.6), (880, 11.0, 3.2), (880, 0, 2.5))

    # ================= CHAPTER 10 (x=900): THE PAYOFF — CREATIVITY =================
    X10 = 900
    _waiting_room(X10, "C10", C10_SLATE, C10_DARK, C10_PETROL, C10_PAPER, C10_YELLOW)
    # stage prop: the vending machine (signature shot) with a glowing bulb
    C.rbox("C10_Machine", (903.6, -2.6, 1.2), (1.5, 0.8, 2.4), C10_PETROL, bevel=0.05)
    C.box("C10_MachineSlot", (903.6, -2.15, 0.7), (1.0, 0.06, 0.4), C10_DARK)
    C.sphere("C10_MachineBulb", (903.6, -2.15, 1.6), (0.35, 0.35, 0.35), C10_BULB, seg=16)
    C.point_light("C10_MachineLight", (903.6, -1.5, 1.8), 80, color=(1.0, 0.8, 0.25))
    nerd10 = C.make_nerd("C10A", (X10, 0.3, 0))
    ctx.park(nerd10, 1, X10)
    ctx.park(nerd10, 10883, X10)
    ctx.standing(nerd10, 10884, X10, 0.3, 0)
    ctx.standing(nerd10, 11453, X10, 0.3, 0)
    ctx.park(nerd10, 11454, X10)
    ctx.lip(nerd10, 10884, 11453)
    C.key(nerd10["head"], "rotation_euler", 10884, (math.radians(-8), 0, 0))
    C.key(nerd10["head"], "rotation_euler", 11453, (math.radians(-8), 0, 0))
    _cam(ctx, 10884, 11453, (903.6, 12.0, 5.4), (902.9, 9.5, 4.9), (900.5, -0.5, 1.8))

    # --- ch10 illu A (x=940): THE MACHINE SPITS OUT THE LIGHTBULB ---
    # Big petrol vending machine, a giant glowing bulb bursting out of its
    # slot with rays, two study cards beside it: STUDY 1 / STUDY 2, 2014.
    _illu_back(940, "C10A", C10_DARK, C10_SLATE, C10_PETROL, C10_PAPER, C10_YELLOW)
    C.rbox("C10A_Machine", (938, -0.6, 1.7), (2.2, 1.0, 3.4), C10_PETROL, bevel=0.05)
    C.box("C10A_MachineTop", (938, -0.6, 3.5), (2.2, 1.0, 0.12), C10_YELLOW)
    C.box("C10A_MachineSlot", (938, -0.05, 0.7), (1.2, 0.06, 0.5), C10_DARK)
    C.sphere("C10A_Bulb", (938, 0.35, 0.9), (0.75, 0.75, 0.75), C10_BULB, seg=24)
    C.cylinder("C10A_BulbBase", (938, 0.35, 0.25), (0, 0, 0), 0.3, 0.4, C10_DARK)
    for k in range(6):
        a = math.radians(k * 60)
        ray = C.box(f"C10A_Ray{k}", (938 + math.cos(a) * 1.15, 0.35, 0.9 + math.sin(a) * 1.15),
                    (0.07, 0.03, 0.32), C10_YELLOW)
        ray.rotation_euler = (0, -a, 0)
    C.point_light("C10A_BulbLight", (938, 1.5, 1.2), 200, color=(1.0, 0.8, 0.25))
    # QC-FIX #2 long-009 S29 (2026-12-05): fix #1 (cards/labels at 941.5/945.0)
    # separated the labels but pushed STUDY 2 past the frame's left edge
    # (screen-left = +X; camera push-in tightens the edge from ~945.6 at
    # f11454 to ~944.9 at f11800, so x=945.0 cropped to "TUDY 2"/"DY 2").
    # Now: ONE merged label "STUDY 1 + 2" centered over BOTH cards, and
    # both cards pulled inward (centers 941.0/943.0, outer edges 940.5/943.5
    # — inside the tightest frame edge with margin at both shot ends).
    for j, cx in enumerate((941.0, 943.0)):
        C.rbox(f"C10A_Study{j}", (cx, -1.0, 1.2), (1.0, 0.06, 1.4), C10_PAPER, bevel=0.03)
    _popup(ctx, "C10A_Lbl2014", "2014", (938, -0.6, 4.2), 11454, 11836, C10_YELLOW, size=0.7)
    _popup(ctx, "C10A_LblS12", "STUDY 1 + 2", (942.0, -1.0, 2.4), 11454, 11836, C10_PETROL, size=0.38)
    _cam(ctx, 11454, 11836, (940, 13.5, 3.6), (940, 11.0, 3.2), (939.5, 0, 2.3))

    # --- ch10 illu B (x=980): 80 PEOPLE SPLIT IN TWO ---
    # 80 heads, two blocks of 40: slate on the left, yellow on the right,
    # split by a petrol divider. "40" over each block, "80" over all.
    _illu_back(980, "C10B", C10_DARK, C10_SLATE, C10_PETROL, C10_PAPER, C10_YELLOW)
    for r in range(5):
        for c in range(8):
            C.sphere(f"C10B_HeadL{r}_{c}", (975.6 + c * 0.55, 0.3, 0.9 + r * 0.5),
                     (0.17, 0.17, 0.17), C10_SLATE, seg=14)
            C.sphere(f"C10B_HeadR{r}_{c}", (980.6 + c * 0.55, 0.3, 0.9 + r * 0.5),
                     (0.17, 0.17, 0.17), C10_YELLOW, seg=14)
    C.box("C10B_Divider", (980, 0.3, 1.9), (0.05, 0.05, 1.3), C10_PETROL)
    _popup(ctx, "C10B_Lbl40L", "40", (977.5, 0.3, 3.7), 11837, 11919, C10_PAPER, size=0.6)
    _popup(ctx, "C10B_Lbl40R", "40", (982.5, 0.3, 3.7), 11837, 11919, C10_YELLOW, size=0.6)
    _popup(ctx, "C10B_Lbl80", "80", (980, 0.3, 4.6), 11837, 11919, C10_YELLOW, size=1.0)
    _cam(ctx, 11837, 11919, (980, 15.5, 4.0), (980, 13.5, 3.6), (980, 0, 2.3))
