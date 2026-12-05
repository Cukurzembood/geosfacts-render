# sets_ch01_05.py — long-009 "Why Do We Get Bored?" chapters 1-5.
# 036 formula (051 proven) BUT with this video's OWN look (deliverable.md):
# a grey WAITING ROOM where the chairs stretch like taffy and the clock
# hands crawl; a giant PHONE BOOK the size of a building (ch04 MAC model
# is the book's home turf in spirit — the two pillars + open book);
# palette SLATE GREY + SIGNAL YELLOW + DEEP PETROL BLUE + WARM PAPER
# WHITE. Nothing reused from long-001..008, long-010 (no detective
# office, hall of mirrors, puppet theater, thermometer, lime) or Shorts,
# nothing from the 051 bedroom palette (no M_WALL/M_FLOOR raw).
# Anti-template gate (Shanty 2 Des 20:36 WIB, HARGA MATI): every chapter has
# its own environment + composition + visual idea; no plain bar chart
# without a story (numbers live as bead grids, dot rows, chair rows, cage
# dots, book stacks); no all-symmetric-centered framing — targets drift
# off-center and cameras vary (low, 3/4, close, wide).
# Hard cuts, push-in per shot, no subtitles, no music. Pop-ups: "?" hook
# ch1, "!" at the "part nobody expects" ch5. All state-change keys land ON
# the camera-cut frame; never two camera states on one frame (051 lesson).
# X-bands: chapter N at X0=(N-1)*100; stage at X0, illu A at X0+40,
# illu B at X0+80. All object names prefixed C{NN}_ (nerds via
# C.make_nerd with tags C01A, C02A, ...).
# Shot cuts are SENTENCE boundaries taken from timings.json word timings
# (source of truth; ch04 ends f4851, ch05 starts f4852), NOT word-count
# proportions — e.g. c01 "anyway" ends f335, c02 "death" ends f1482,
# c03 "situation" ends f2601, c04 "you" (s2 "off it") ends f4256,
# c05 "endless" ends f5562. Two short beats are real, not errors:
# ch03 shot 1 is 154f (the three-failures sentence is spoken fast) and
# ch05 shot 2 is 205f (the "nobody expects / animals too" bridge).
import math

import bpy

import common as C

SHOTS = [
    (1, 335, "ch1-stage-waiting-room-hook"),
    (336, 738, "ch1-illu-bare-room-shock-button"),
    (739, 1114, "ch1-illu-vending-machine-lightbulb"),
    (1115, 1482, "ch2-stage-dickens-giant-book"),
    (1483, 1844, "ch2-illu-pascal-empty-room"),
    (1845, 2447, "ch2-illu-eastwood-definition-glass"),
    (2448, 2601, "ch3-stage-three-failures"),
    (2602, 3030, "ch3-illu-surveys-2in3-91in100"),
    (3031, 3794, "ch3-illu-mac-book-two-pillars"),
    (3795, 4256, "ch4-stage-two-tasks-focus-meaning"),
    (4257, 4517, "ch4-illu-not-tired-not-sad"),
    (4518, 4851, "ch4-illu-waiting-84-people"),
    (4852, 5562, "ch5-stage-clock-attention"),
    (5563, 5767, "ch5-illu-animals-too-cages"),
    (5768, 6158, "ch5-illu-mink-cages-29-13v16"),
]


def _pal(prefix):
    """This video's palette: slate grey + signal yellow + petrol + paper."""
    return {
        "slate": C.mat(prefix + "_Slate", (0.32, 0.34, 0.38), 0.9),
        "slate2": C.mat(prefix + "_Slate2", (0.17, 0.18, 0.22), 0.9),
        "yellow": C.mat(prefix + "_Yellow", (1.0, 0.78, 0.08), 0.55,
                        emit=(1.0, 0.72, 0.05), emit_strength=0.9),
        "yellow_dim": C.mat(prefix + "_YellowDim", (0.62, 0.48, 0.10), 0.7),
        "petrol": C.mat(prefix + "_Petrol", (0.05, 0.25, 0.32), 0.8),
        "petrol2": C.mat(prefix + "_Petrol2", (0.10, 0.38, 0.48), 0.7),
        "paper": C.mat(prefix + "_Paper", (0.96, 0.93, 0.86), 0.85),
        "paper_dark": C.mat(prefix + "_PaperDark", (0.72, 0.69, 0.60), 0.85),
    }


def _room(X0, tag, P):
    """Waiting-room base: slate floor + walls, yellow floor strip."""
    C.box(f"{tag}_Floor", (X0, 0, -0.1), (8, 6, 0.1), P["slate2"])
    C.box(f"{tag}_Wall", (X0, -5, 3.0), (8, 0.15, 3.0), P["slate"])
    C.box(f"{tag}_WallL", (X0 - 7.5, 0, 3.0), (0.15, 6, 3.0), P["slate"])
    C.box(f"{tag}_FloorStrip", (X0, 2.6, 0.02), (6.0, 0.03, 0.08), P["yellow"])
    C.point_light(f"{tag}_Fill", (X0, 3.0, 5.0), 320, color=(1.0, 0.95, 0.85))
    C.point_light(f"{tag}_Petrol", (X0, -1.0, 4.0), 150, color=(0.35, 0.65, 0.75))


def _illus(X0, tag, P):
    """Illustration set: slate floor + tall slate backdrop, yellow strip."""
    C.box(f"{tag}_Floor", (X0, 0, -0.1), (10, 6, 0.1), P["slate2"])
    C.box(f"{tag}_Back", (X0, -2.5, 3.5), (9, 0.15, 3.5), P["slate"])
    # NOTE: C.box takes half-extents, so panel dims are halved
    # and y sits proud of the back-wall face (-2.35)
    C.box(f"{tag}_PanelL", (X0 - 4.2, -2.32, 2.5), (0.7, 0.02, 1.1), P["slate2"])
    C.box(f"{tag}_PanelR", (X0 + 4.2, -2.32, 2.5), (0.7, 0.02, 1.1), P["slate2"])
    C.box(f"{tag}_FloorStrip", (X0, 2.6, 0.02), (8.0, 0.03, 0.08), P["yellow"])
    C.point_light(f"{tag}_Light", (X0, 4.0, 5.0), 420, color=(1.0, 0.95, 0.8))
    C.point_light(f"{tag}_Warm", (X0 - 3.5, 3.5, 3.0), 150, color=(1.0, 0.82, 0.55))
    C.point_light(f"{tag}_Warm2", (X0 + 3.5, 3.5, 3.0), 120, color=(1.0, 0.82, 0.55))


def _mini(tag, x, y, z, s, body_mat, P):
    """Small standing figure (legs + capsule body + round head), ~2.2*s tall."""
    C.capsule(f"{tag}_LegL", (x - 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, P["slate2"])
    C.capsule(f"{tag}_LegR", (x + 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, P["slate2"])
    C.capsule(f"{tag}_Body", (x, y, z + 0.95 * s), (0, 0, 0),
              0.26 * s, 0.65 * s, body_mat)
    C.sphere(f"{tag}_Head", (x, y, z + 1.85 * s),
             (0.33 * s, 0.30 * s, 0.33 * s), P["paper"], seg=20)


def _stack(tag, x, y, z0, n, P, file_h=0.5):
    """Stack of n paper books/files (paper boxes with a yellow label stripe)."""
    for i in range(n):
        C.rbox(f"{tag}_File{i}", (x, y, z0 + file_h / 2 + i * file_h),
               (1.7, 1.1, file_h * 0.9), P["paper"], bevel=0.03)
        C.box(f"{tag}_Label{i}", (x, y + 0.56, z0 + file_h / 2 + i * file_h),
              (0.5, 0.02, 0.08), P["yellow"])


def _clock(tag, x, y, z, r, P, hand_deg=25):
    """Wall clock facing +Y (camera): paper face, crawling hands."""
    _ring = C.torus(f"{tag}_Ring", (x, y, z), P["paper"], major=r, minor=0.07)
    _ring.rotation_euler = (math.radians(90), 0, 0)
    C.cylinder(f"{tag}_Face", (x, y, z), (math.radians(90), 0, 0),
               r - 0.05, 0.06, P["paper"])
    _h1 = C.box(f"{tag}_HandH", (x, y + 0.06, z + r * 0.25),
                (0.05, 0.03, r * 0.3), P["slate"])
    _h1.rotation_euler = (0, math.radians(hand_deg), 0)
    _h2 = C.box(f"{tag}_HandM", (x, y + 0.08, z + r * 0.45),
                (0.04, 0.03, r * 0.5), P["yellow"])
    _h2.rotation_euler = (0, math.radians(-hand_deg * 2), 0)
    C.sphere(f"{tag}_Pin", (x, y + 0.1, z), (0.08, 0.08, 0.08), P["yellow"], seg=10)


def _chair(tag, x, y, z, P, stretch=1.0, seat_mat=None):
    """Waiting-room chair; stretch > 1 pulls the seat out like taffy."""
    seat = seat_mat or P["petrol"]
    C.rbox(f"{tag}_Seat", (x, y, z + 0.55), (1.6 * stretch, 0.9, 0.18), seat)
    C.rbox(f"{tag}_Back", (x, y - 0.4, z + 1.0), (1.6 * stretch, 0.16, 1.0), seat)
    for dx, dy in ((-0.65 * stretch, -0.35), (0.65 * stretch, -0.35),
                   (-0.65 * stretch, 0.35), (0.65 * stretch, 0.35)):
        C.cylinder(f"{tag}_Leg{dx}{dy}", (x + dx, y + dy, z + 0.28), (0, 0, 0),
                   0.06, 0.55, P["slate2"])


def _eye(tag, x, y, z, s, P):
    """Big eye facing +Y: paper ball + petrol iris + dark pupil."""
    C.sphere(f"{tag}_Ball", (x, y, z), (0.3 * s, 0.2 * s, 0.3 * s), P["paper"], seg=20)
    C.sphere(f"{tag}_Iris", (x, y + 0.22 * s, z), (0.16 * s, 0.1 * s, 0.16 * s),
             P["petrol2"], seg=16)
    C.sphere(f"{tag}_Pupil", (x, y + 0.32 * s, z), (0.07 * s, 0.07 * s, 0.07 * s),
             P["slate2"], seg=10)


def _cross(tag, x, y, z, s, P):
    """Yellow X (cross-out) on a vertical plane facing +Y."""
    _a = C.box(f"{tag}_Bar1", (x, y, z), (0.06, 0.04, 0.55 * s), P["yellow"])
    _a.rotation_euler = (0, math.radians(35), 0)
    _b = C.box(f"{tag}_Bar2", (x, y, z), (0.06, 0.04, 0.55 * s), P["yellow"])
    _b.rotation_euler = (0, math.radians(-35), 0)


def _open_book(tag, x, y, z, w, h, P, tilt=12):
    """Giant open book standing against the back wall (two paper pages)."""
    _l = C.rbox(f"{tag}_PageL", (x - w / 2, y, z), (w, 0.12, h), P["paper"])
    _l.rotation_euler = (0, 0, math.radians(tilt))
    _r = C.rbox(f"{tag}_PageR", (x + w / 2, y, z), (w, 0.12, h), P["paper_dark"])
    _r.rotation_euler = (0, 0, math.radians(-tilt))
    C.box(f"{tag}_Spine", (x, y + 0.02, z), (0.12, 0.14, h / 2 - 0.1), P["yellow"])


def _cam(ctx, fa, fb, locA, locB, tgt):
    ctx.cam_key(fa, locA, tgt, "LINEAR")
    ctx.cam_key(fb, locB, tgt, "CONSTANT")


def _face_cam(obj, cam):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"


def build(ctx):
    P1 = _pal("C01")
    P2 = _pal("C02")
    P3 = _pal("C03")
    P4 = _pal("C04")
    P5 = _pal("C05")

    # ================= CHAPTER 1 (x=0): WAITING ROOM =================
    _room(0, "C01S", P1)
    # the signature clock: hands barely past twelve, crawling
    _clock("C01S_Clock", -1.8, -4.75, 3.4, 1.1, P1, hand_deg=8)
    # chairs stretched like taffy flank the nerd (one long, one normal)
    _chair("C01S_ChairL", -2.9, 0.6, 0, P1, stretch=1.9, seat_mat=P1["petrol"])
    _chair("C01S_ChairR", 2.7, -0.4, 0, P1, stretch=1.0, seat_mat=P1["slate"])
    C.rbox("C01S_Rug", (0, 1.6, 0.03), (2.6, 1.8, 0.05), P1["paper_dark"])
    # side table with a magazine stack + floor lamp so the room is not a void
    C.rbox("C01S_Table", (-3.6, -3.4, 0.75), (1.4, 1.0, 0.12), P1["slate2"])
    _stack("C01S_Mags", -3.6, -3.4, 0.85, 3, P1, file_h=0.12)
    C.cylinder("C01S_LampPole", (3.6, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P1["slate"])
    C.cone("C01S_LampShade", (3.6, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P1["yellow"])
    C.point_light("C01S_WarmLamp", (3.6, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))

    # --- illu A (x=40): bare room, one chair, the shock button ---
    _illus(40, "C01A", P1)
    _chair("C01A_Chair", 37.6, 0.2, 0, P1, stretch=1.0, seat_mat=P1["paper_dark"])
    # pedestal + big signal-yellow button, ringed in yellow
    C.cylinder("C01A_Ped", (41.8, 0, 0.7), (0, 0, 0), 0.5, 1.4, P1["petrol"])
    C.cylinder("C01A_Button", (41.8, 0, 1.55), (0, 0, 0), 0.45, 0.25, P1["yellow"])
    _ring = C.torus("C01A_Ring", (41.8, 0, 1.45), P1["yellow"], major=0.62, minor=0.05)
    _ring.rotation_euler = (math.radians(90), 0, 0)
    # a small figure standing at the button, hand almost on it
    _mini("C01A_Fig", 40.4, 0.3, 0, 0.9, P1["paper"], P1)
    # fifteen minutes as fifteen yellow dots in a row on the back wall
    for i in range(15):
        C.sphere(f"C01A_Min{i}", (37.2 + i * 0.36, -2.28, 4.4),
                 (0.09, 0.09, 0.09), P1["yellow"], seg=10)
    C.rbox("C01A_Rug", (40, 1.8, 0.03), (2.2, 1.4, 0.05), P1["paper_dark"])

    # --- illu B (x=80): vending machine spitting out a glowing lightbulb ---
    _illus(80, "C01B", P1)
    C.rbox("C01B_Machine", (80, -1.2, 2.3), (3.2, 1.6, 4.6), P1["petrol"])
    C.box("C01B_Window", (80, -0.35, 2.8), (1.1, 0.03, 1.6), P1["paper_dark"])
    # shelves of small products inside the window
    for i, x in enumerate((79.3, 80.0, 80.7)):
        C.rbox(f"C01B_Prod{i}", (x, -0.35, 3.3), (0.5, 0.3, 0.4),
               P1["yellow"] if i == 1 else P1["paper"])
    # the glowing bulb half-out of the dispensing slot
    C.sphere("C01B_Bulb", (80, -0.2, 1.35), (0.5, 0.5, 0.5), P1["yellow"], seg=20)
    C.cylinder("C01B_BulbBase", (80, -0.2, 0.85), (0, 0, 0), 0.2, 0.3, P1["slate2"])
    C.box("C01B_Slot", (80, -0.35, 1.05), (1.3, 0.04, 0.18), P1["slate2"])
    C.box("C01B_CoinSlot", (81.3, -0.35, 3.6), (0.25, 0.04, 0.5), P1["yellow"])
    # a big bulb glowing above the machine + coins scattered on the floor
    C.sphere("C01B_TopBulb", (80, -1.2, 5.1), (0.7, 0.7, 0.7), P1["yellow"], seg=20)
    for i, (x, y) in enumerate(((78.2, 1.2), (79.0, 1.6), (81.8, 1.3))):
        C.cylinder(f"C01B_Coin{i}", (x, y, 0.06), (0, 0, 0), 0.22, 0.08, P1["yellow"])

    # --- nerd ch1 (stage shot 1 only) ---
    nerd1 = C.make_nerd("C01A", (0, 0.3, 0))
    ctx.park(nerd1, 1, 0)
    ctx.standing(nerd1, 1, 0, 0.3)
    ctx.standing(nerd1, 335, 0, 0.3)
    ctx.park(nerd1, 336, 0)
    ctx.lip(nerd1, 1, 335)
    C.key(nerd1["head"], "rotation_euler", 1, (math.radians(-8), 0, 0))
    C.key(nerd1["head"], "rotation_euler", 335, (math.radians(-8), 0, 0))

    # --- pop-up "?" (yellow) at the hook ---
    qmark = C.text_popup("C01_QMark", "?", (1.6, 0.8, 3.5), P1["yellow"], size=1.4)
    _face_cam(qmark, ctx.cam)
    C.key(qmark, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(qmark, ctx.word_frame("shock", 60), 335)

    # --- cameras ch1 (off-center targets, varied heights) ---
    _cam(ctx, 1, 335, (3.2, 9.6, 4.6), (2.6, 7.2, 4.0), (-0.3, -1.0, 2.1))
    _cam(ctx, 336, 738, (41.5, 13.0, 3.4), (41.0, 9.6, 3.0), (40, 0, 2.0))
    _cam(ctx, 739, 1114, (78.5, 12.5, 4.2), (79.5, 9.0, 3.4), (80, -0.5, 2.4))

    # ================= CHAPTER 2 (x=100): DICKENS 1852 =================
    _room(100, "C02S", P2)
    # giant open book (Bleak House) standing behind the nerd
    _open_book("C02S_Book", 100, -4.55, 2.0, 1.5, 2.4, P2, tilt=12)
    # quill + inkpot on a side table, bookshelf stack beside the book
    C.cylinder("C02S_Inkpot", (96.8, -3.6, 0.95), (0, 0, 0), 0.16, 0.3, P2["petrol"])
    _quill = C.cylinder("C02S_Quill", (96.8, -3.6, 1.3), (0, math.radians(25), 0),
                        0.04, 0.9, P2["paper"])
    C.rbox("C02S_Table", (96.8, -3.6, 0.75), (1.4, 1.0, 0.12), P2["slate2"])
    _stack("C02S_Shelf", 103.2, -4.2, 0.9, 4, P2, file_h=0.35)
    C.cylinder("C02S_LampPole", (103.6, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P2["slate"])
    C.cone("C02S_LampShade", (103.6, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P2["yellow"])
    C.point_light("C02S_WarmLamp", (103.6, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))

    # --- illu A (x=140): Pascal's empty room — one man, one chair ---
    _illus(140, "C02A", P2)
    _chair("C02A_Chair", 140, 0, 0, P2, stretch=1.0, seat_mat=P2["petrol"])
    _mini("C02A_Man", 140, 0, 0.6, 0.95, P2["paper"], P2)
    # one small high window + a patch of sun on the bare floor
    C.rbox("C02A_WinFrame", (138.2, -2.32, 4.6), (1.0, 0.06, 1.2), P2["paper"])
    C.box("C02A_WinGlass", (138.2, -2.28, 4.6), (0.4, 0.03, 0.5), P2["petrol2"])
    C.rbox("C02A_SunPatch", (141.8, 1.4, 0.04), (1.4, 1.0, 0.04), P2["yellow_dim"])

    # --- illu B (x=180): Eastwood's definition — wanting, kept from engaging ---
    _illus(180, "C02B", P2)
    # every theory pulled together: a stack of five books, screen-left
    _stack("C02B_Theories", 176.8, -1.2, 0.9, 5, P2, file_h=0.4)
    # glass wall between the figure and the glowing activity
    C.box("C02B_Glass", (180, 0, 1.6), (1.1, 0.06, 1.3), P2["petrol2"])
    C.box("C02B_GlassTop", (180, 0, 2.95), (1.15, 0.08, 0.08), P2["yellow"])
    C.box("C02B_GlassBot", (180, 0, 0.25), (1.15, 0.08, 0.08), P2["yellow"])
    _mini("C02B_Fig", 178.0, 0.4, 0, 1.0, P2["paper"], P2)
    # the satisfying activity, glowing just out of reach: bulb + open book
    C.cylinder("C02B_Ped", (182.2, 0, 0.7), (0, 0, 0), 0.5, 1.4, P2["slate2"])
    C.sphere("C02B_Bulb", (182.2, 0, 1.9), (0.45, 0.45, 0.45), P2["yellow"], seg=20)
    C.rbox("C02B_Book", (182.2, 0, 1.45), (0.9, 0.6, 0.12), P2["paper"])

    nerd2 = C.make_nerd("C02A", (100, 0.3, 0))
    ctx.park(nerd2, 1, 100)
    ctx.park(nerd2, 1114, 100)
    ctx.standing(nerd2, 1115, 100, 0.3)
    ctx.standing(nerd2, 1482, 100, 0.3)
    ctx.park(nerd2, 1483, 100)
    ctx.lip(nerd2, 1115, 1482)
    C.key(nerd2["head"], "rotation_euler", 1115, (math.radians(-8), 0, 0))
    C.key(nerd2["head"], "rotation_euler", 1482, (math.radians(-8), 0, 0))

    _cam(ctx, 1115, 1482, (103.7, 11.0, 3.6), (103.0, 8.6, 3.2), (100, -1.0, 2.2))
    _cam(ctx, 1483, 1844, (140, 13.5, 4.6), (140, 9.8, 3.8), (140, 0, 2.0))
    _cam(ctx, 1845, 2447, (178.5, 12.5, 4.8), (179.0, 9.2, 4.0), (180, 0, 2.2))

    # ================= CHAPTER 3 (x=200): THREE THINGS GO WRONG =================
    _room(200, "C03S", P3)
    # three pedestals behind the nerd, one object per failure:
    # 1. attention — a big eye; 2. noticing the failure — a mirror;
    # 3. blaming the situation — a yellow arrow pointing away
    for i, x in enumerate((197.6, 200.0, 202.4)):
        C.cylinder(f"C03S_Ped{i}", (x, -1.5, 0.65), (0, 0, 0), 0.45, 1.3, P3["slate2"])
    _eye("C03S_Eye", 197.6, -1.5, 1.9, 1.6, P3)
    C.rbox("C03S_MirrorFrame", (200.0, -1.5, 2.0), (0.9, 0.12, 1.2), P3["petrol"])
    C.box("C03S_MirrorGlass", (200.0, -1.42, 2.0), (0.35, 0.03, 0.5), P3["paper"])
    C.cylinder("C03S_ArrowShaft", (202.4, -1.5, 1.9), (0, math.radians(90), 0),
               0.07, 0.9, P3["yellow"])
    C.cone("C03S_ArrowHead", (202.4 + 0.65, -1.5, 1.9), (0, math.radians(90), 0),
           0.2, 0.45, P3["yellow"])
    C.rbox("C03S_Rug", (200, 1.6, 0.03), (2.6, 1.8, 0.05), P3["paper_dark"])
    C.cylinder("C03S_LampPole", (203.6, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P3["slate"])
    C.cone("C03S_LampShade", (203.6, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P3["yellow"])
    C.point_light("C03S_WarmLamp", (203.6, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))

    # --- illu A (x=240): surveys — 2-in-3 students, 91-in-100 young Americans ---
    _illus(240, "C03A", P3)
    # left: three students at desks, two slumped-bored (yellow) one awake
    for i, x in enumerate((236.4, 237.8, 239.2)):
        bored = (i < 2)
        _mini(f"C03A_Stu{i}", x, 0.4, 0, 0.95,
              P3["yellow"] if bored else P3["paper"], P3)
        C.rbox(f"C03A_Desk{i}", (x, 1.1, 0.55), (0.9, 0.6, 0.12), P3["slate2"])
    C.box("C03A_Divider", (240.2, 0, 2.2), (0.04, 0.04, 2.2), P3["yellow"])
    # right: 91 yellow beads of 100 on the back wall (10x10 grid)
    for n in range(100):
        j, i = divmod(n, 10)
        x = 241.2 + i * 0.42
        z = 0.8 + j * 0.42
        C.sphere(f"C03A_Bead{n}", (x, -2.28, z), (0.13, 0.13, 0.13),
                 P3["yellow"] if n < 91 else P3["paper"], seg=10)

    # --- illu B (x=280): the MAC model as physical things ---
    _illus(280, "C03B", P3)
    # giant open book in the middle, two pillars flanking it
    _open_book("C03B_Book", 280, -1.6, 1.2, 1.6, 2.2, P3, tilt=10)
    C.rbox("C03B_PillarA", (276.5, -1.6, 1.3), (0.9, 0.9, 2.6), P3["yellow_dim"])
    _eye("C03B_PillarEye", 276.5, -1.6, 2.95, 1.2, P3)
    C.rbox("C03B_PillarM", (283.5, -1.6, 1.3), (0.9, 0.9, 2.6), P3["petrol"])
    C.sphere("C03B_PillarBulb", (283.5, -1.6, 2.95), (0.45, 0.45, 0.45),
             P3["yellow"], seg=20)
    # the small figure caught between the two pillars, looking up
    _mini("C03B_Fig", 280, 0.6, 0, 1.0, P3["paper"], P3)
    # yellow arrows from each pillar toward the book
    for i, x in enumerate((278.2, 281.8)):
        _a = C.cylinder(f"C03B_Arrow{i}", (x, -1.6, 2.2), (0, math.radians(90), 0),
                        0.05, 0.8, P3["yellow"])

    nerd3 = C.make_nerd("C03A", (200, 0.3, 0))
    ctx.park(nerd3, 1, 200)
    ctx.park(nerd3, 2447, 200)
    ctx.standing(nerd3, 2448, 200, 0.3)
    ctx.standing(nerd3, 2601, 200, 0.3)
    ctx.park(nerd3, 2602, 200)
    ctx.lip(nerd3, 2448, 2601)
    C.key(nerd3["head"], "rotation_euler", 2448, (math.radians(-8), 0, 0))
    C.key(nerd3["head"], "rotation_euler", 2601, (math.radians(-8), 0, 0))

    _cam(ctx, 2448, 2601, (203.2, 10.0, 5.0), (202.4, 7.4, 4.4), (199.5, -1.0, 2.1))
    _cam(ctx, 2602, 3030, (240, 14.5, 4.4), (240, 10.4, 3.8), (240, -1.0, 2.6))
    _cam(ctx, 3031, 3794, (280, 13.0, 4.0), (280, 9.6, 3.5), (279.0, 0, 2.0))

    # ================= CHAPTER 4 (x=300): ATTENTION PLUS MEANING =================
    _room(300, "C04S", P4)
    # two tasks behind the nerd: left, easy to focus on (yellow spinning
    # top); right, means the world (petrol book stack). One bores you
    # without meaning, the other without focus.
    C.cylinder("C04S_PedL", (297.5, -1.5, 0.65), (0, 0, 0), 0.45, 1.3, P4["slate2"])
    C.cylinder("C04S_PedR", (302.5, -1.5, 0.65), (0, 0, 0), 0.45, 1.3, P4["slate2"])
    C.cone("C04S_Top", (297.5, -1.5, 1.7), (0, 0, 0), 0.4, 0.7, P4["yellow"])
    C.cylinder("C04S_TopStem", (297.5, -1.5, 2.15), (0, 0, 0), 0.05, 0.3, P4["slate2"])
    _stack("C04S_Books", 302.5, -1.5, 1.35, 3, P4, file_h=0.3)
    # attention sliding off: a yellow arrow skidding off the right pedestal
    _s = C.cylinder("C04S_Slide", (303.4, -0.6, 1.3), (0, 0, math.radians(35)),
                    0.05, 1.0, P4["yellow"])
    C.rbox("C04S_Rug", (300, 1.6, 0.03), (2.6, 1.8, 0.05), P4["paper_dark"])
    C.cylinder("C04S_LampPole", (296.4, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P4["slate"])
    C.cone("C04S_LampShade", (296.4, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P4["yellow"])
    C.point_light("C04S_WarmLamp", (296.4, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))

    # --- illu A (x=340): not tiredness, not sadness — both crossed out ---
    _illus(340, "C04A", P4)
    # left: a bed (tiredness) with a yellow X above it
    C.rbox("C04A_BedFrame", (336.5, 0, 0.45), (2.4, 1.4, 0.5), P4["slate2"])
    C.rbox("C04A_Mattress", (336.5, 0, 0.85), (2.2, 1.2, 0.25), P4["paper"])
    C.rbox("C04A_Pillow", (335.7, 0, 1.05), (0.6, 1.0, 0.18), P4["paper_dark"])
    _cross("C04A_XBed", 336.5, 0.6, 2.6, 1.6, P4)
    C.box("C04A_Divider", (340, 0, 2.2), (0.04, 0.04, 2.2), P4["yellow"])
    # right: a rain cloud + tear drop (sadness) with a yellow X above it
    C.sphere("C04A_Cloud1", (343.2, 0, 3.4), (0.6, 0.6, 0.5), P4["paper"], seg=20)
    C.sphere("C04A_Cloud2", (343.9, 0, 3.2), (0.7, 0.7, 0.55), P4["paper"], seg=20)
    C.sphere("C04A_Cloud3", (344.5, 0, 3.4), (0.55, 0.55, 0.45), P4["paper"], seg=20)
    C.cone("C04A_Tear", (343.9, 0, 2.2), (0, 0, 0), 0.25, 0.6, P4["petrol2"])
    _cross("C04A_XCloud", 343.9, 0.6, 4.4, 1.6, P4)

    # --- illu B (x=380): 84 people waiting — 84 dots + clock + chairs ---
    _illus(380, "C04B", P4)
    for n in range(84):
        j, i = divmod(n, 12)
        x = 377.0 + i * 0.55
        z = 1.0 + j * 0.5
        C.sphere(f"C04B_Dot{n}", (x, -2.28, z), (0.13, 0.13, 0.13),
                 P4["yellow"] if n % 3 else P4["paper"], seg=10)
    # big waiting-room clock on a stand, foreground left
    C.cylinder("C04B_ClockPole", (376.6, 1.2, 1.1), (0, 0, 0), 0.08, 2.2, P4["slate2"])
    _clock("C04B_Clock", 376.6, 1.2, 2.6, 0.85, P4, hand_deg=40)
    # three waiting chairs, foreground right
    for i, x in enumerate((381.6, 382.9, 384.2)):
        _chair(f"C04B_Chair{i}", x, 1.2, 0, P4, stretch=1.0, seat_mat=P4["petrol"])

    nerd4 = C.make_nerd("C04A", (300, 0.3, 0))
    ctx.park(nerd4, 1, 300)
    ctx.park(nerd4, 3794, 300)
    ctx.standing(nerd4, 3795, 300, 0.3)
    ctx.standing(nerd4, 4256, 300, 0.3)
    ctx.park(nerd4, 4257, 300)
    ctx.lip(nerd4, 3795, 4256)
    C.key(nerd4["head"], "rotation_euler", 3795, (math.radians(-8), 0, 0))
    C.key(nerd4["head"], "rotation_euler", 4256, (math.radians(-8), 0, 0))

    _cam(ctx, 3795, 4256, (298.0, 7.8, 3.8), (298.8, 6.2, 3.3), (299.5, -2.5, 1.9))
    _cam(ctx, 4257, 4517, (340, 13.5, 4.6), (340, 9.8, 3.8), (340, 0, 2.0))
    _cam(ctx, 4518, 4851, (382, 13.5, 4.6), (381, 10.2, 3.9), (380, 0, 2.4))

    # ================= CHAPTER 5 (x=400): WHY BOREDOM STRETCHES TIME =================
    _room(400, "C05S", P5)
    # giant clock on the back wall; a yellow arrow runs from the nerd's
    # head to the clock — attention with nowhere to go lands on the clock
    _clock("C05S_Clock", 400, -4.75, 3.2, 1.4, P5, hand_deg=55)
    _a = C.cylinder("C05S_ArrowShaft", (400.6, -1.6, 3.0), (math.radians(35), 0, 0),
                    0.06, 2.2, P5["yellow"])
    C.cone("C05S_ArrowHead", (400.6, -2.9, 3.9), (math.radians(-55), 0, 0),
           0.2, 0.45, P5["yellow"])
    # one taffy chair left, one normal chair right — the room is waiting
    _chair("C05S_ChairL", 397.0, 0.6, 0, P5, stretch=1.9, seat_mat=P5["petrol"])
    _chair("C05S_ChairR", 403.0, -0.4, 0, P5, stretch=1.0, seat_mat=P5["slate"])
    C.rbox("C05S_Rug", (400, 1.6, 0.03), (2.6, 1.8, 0.05), P5["paper_dark"])
    C.cylinder("C05S_LampPole", (396.4, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P5["slate"])
    C.cone("C05S_LampShade", (396.4, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P5["yellow"])
    C.point_light("C05S_WarmLamp", (396.4, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))

    # --- illu A (x=440): animals get bored too — three cages, three animals ---
    _illus(440, "C05A", P5)
    for tag, x, body, head_mat in (("C05A_CageMink", 436.5, "mink", P5["slate2"]),
                                   ("C05A_CageBird", 440.0, "bird", P5["yellow"]),
                                   ("C05A_CageDog", 443.5, "dog", P5["paper"])):
        # cage: floor tray + 4 bars + top bar
        C.rbox(f"{tag}_Tray", (x, 0, 0.15), (2.0, 1.4, 0.3), P5["slate2"])
        C.box(f"{tag}_Top", (x, 0, 2.6), (1.0, 0.04, 0.08), P5["slate2"])
        for dx in (-0.9, 0.9):
            C.cylinder(f"{tag}_Bar{dx}", (x + dx, 0, 1.4), (0, 0, 0),
                       0.05, 2.4, P5["slate2"])
        if body == "mink":
            C.capsule(f"{tag}_Body", (x, 0, 0.8), (0, 0, math.radians(90)),
                      0.22, 0.6, P5["slate"])
            C.sphere(f"{tag}_Head", (x + 0.55, 0, 1.0), (0.22, 0.22, 0.22),
                     P5["paper"], seg=14)
        elif body == "bird":
            C.sphere(f"{tag}_Body", (x, 0, 1.0), (0.35, 0.35, 0.35), head_mat, seg=16)
            C.cone(f"{tag}_Beak", (x, 0.45, 1.0), (math.radians(90), 0, 0),
                   0.1, 0.3, P5["yellow_dim"])
        else:
            C.capsule(f"{tag}_Body", (x, 0, 0.9), (0, 0, math.radians(90)),
                      0.28, 0.6, P5["paper"])
            C.sphere(f"{tag}_Head", (x + 0.6, 0, 1.2), (0.3, 0.3, 0.3),
                     P5["paper"], seg=16)
            C.cone(f"{tag}_Ear", (x + 0.55, 0, 1.6), (0, 0, 0),
                   0.1, 0.35, P5["paper_dark"])

    # --- illu B (x=480): the mink study — 29 mink, 13 enriched vs 16 bare ---
    # QC-FIX long-009 S15 (2026-12-05): the dots + interior used to sit INSIDE
    # the solid cage frames (y=-0.5, behind the camera-side face) so the
    # render showed two empty boxes. Everything now sits PROUD of the
    # camera-side face (+Y, the S15 camera looks from y=12..16 toward -Y):
    # enriched face y=0.8 -> items at y=0.95; bare face y=0.3 -> dots at
    # y=0.45. Count labels "13" / "16" float above each cage.
    _illus(480, "C05B", P5)
    # big enriched cage, screen-left: water pool + tunnel + chew sticks
    # + 13 yellow mink-dots in two rows, all on the front face
    C.rbox("C05B_EnrichFrame", (476.5, -0.5, 1.5), (3.4, 2.6, 3.0), P5["petrol"])
    C.box("C05B_EnrichHole", (476.5, -0.5, 1.5), (1.5, 1.2, 1.35), P5["slate2"])
    C.box("C05B_Water", (475.8, 0.95, 0.45), (0.7, 0.9, 0.12), P5["petrol2"])
    _tun = C.torus("C05B_Tunnel", (477.6, 0.95, 1.0), P5["yellow"],
                   major=0.35, minor=0.08)
    _tun.rotation_euler = (math.radians(90), 0, 0)
    C.cylinder("C05B_Chew1", (476.0, 0.95, 1.9), (0, 0, math.radians(40)),
               0.05, 0.7, P5["paper"])
    C.cylinder("C05B_Chew2", (477.2, 0.95, 1.9), (0, 0, math.radians(-40)),
               0.05, 0.7, P5["paper"])
    for n in range(13):
        j, i = divmod(n, 7)
        C.sphere(f"C05B_EnrichMink{n}", (475.3 + i * 0.4, 0.95, 2.35 + j * 0.4),
                 (0.13, 0.13, 0.13), P5["yellow"], seg=10)
    # small bare cage, screen-right: nothing inside but 16 slate mink-dots
    # on the front face (8 per row, kept inside the 2.0-wide face)
    C.rbox("C05B_BareFrame", (483.5, -0.5, 1.0), (2.0, 1.6, 2.0), P5["slate2"])
    C.box("C05B_BareHole", (483.5, -0.5, 1.0), (0.85, 0.7, 0.9), P5["slate"])
    for n in range(16):
        j, i = divmod(n, 8)
        C.sphere(f"C05B_BareMink{n}", (482.75 + i * 0.22, 0.45, 1.35 + j * 0.35),
                 (0.11, 0.11, 0.11), P5["paper_dark"], seg=10)
    # count labels above each cage (pop in/out with the shot)
    _lbl13 = C.text_popup("C05B_Lbl13", "13", (476.5, 1.0, 3.7), P5["yellow"], size=0.7)
    _face_cam(_lbl13, ctx.cam)
    C.key(_lbl13, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(_lbl13, 5768, 6158)
    _lbl16 = C.text_popup("C05B_Lbl16", "16", (483.5, 1.0, 2.7), P5["paper"], size=0.7)
    _face_cam(_lbl16, ctx.cam)
    C.key(_lbl16, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(_lbl16, 5768, 6158)

    nerd5 = C.make_nerd("C05A", (400, 0.3, 0))
    ctx.park(nerd5, 1, 400)
    ctx.park(nerd5, 4851, 400)
    ctx.standing(nerd5, 4852, 400, 0.3)
    ctx.standing(nerd5, 5562, 400, 0.3)
    ctx.park(nerd5, 5563, 400)
    ctx.lip(nerd5, 4852, 5562)
    C.key(nerd5["head"], "rotation_euler", 4852, (math.radians(-8), 0, 0))
    C.key(nerd5["head"], "rotation_euler", 5562, (math.radians(-8), 0, 0))

    # --- pop-up "!" (yellow) at "the part nobody expects" ---
    bang = C.text_popup("C05_Bang", "!", (441.5, 1.0, 4.2), P5["yellow"], size=1.2)
    _face_cam(bang, ctx.cam)
    C.key(bang, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(bang, ctx.word_frame("expects", 5606), 5767)

    _cam(ctx, 4852, 5562, (403.7, 10.0, 3.6), (402.8, 7.4, 3.2), (399.5, -1.0, 2.2))
    _cam(ctx, 5563, 5767, (440, 13.5, 4.4), (440, 9.6, 3.7), (440, 0, 2.0))
    _cam(ctx, 5768, 6158, (478.5, 16.0, 5.5), (479.5, 12.0, 4.8), (480, 0, 2.2))
