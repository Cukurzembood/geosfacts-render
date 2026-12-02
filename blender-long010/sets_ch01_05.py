# sets_ch01_05.py — long-010 "Why Do We Lie?" chapters 1-5.
# 036 formula (051 proven) BUT with this video's OWN look (deliverable.md):
# a detective office at night turned into a HALL OF MIRRORS (each mirror
# shows a slightly different version of the same scene); a PUPPET THEATER
# whose strings are glowing sentences; palette CHARCOAL BLACK + ELECTRIC
# LIME + WARM CREAM. Nothing reused from long-001..009 or Shorts, nothing
# from the 051 indigo/amber bedroom palette (no M_WALL/M_FLOOR raw).
# Anti-template gate (Shanty 2 Des 20:36 WIB, HARGA MATI): every chapter has
# its own environment + composition + visual idea; no plain bar chart
# without a story (numbers live as case-file stacks, block towers,
# evidence cards, puppet beads); no all-symmetric-centered framing —
# targets drift off-center and cameras vary (low, 3/4, close, wide).
# Hard cuts, push-in per shot, no subtitles, no music. Pop-ups: "?" hook
# ch1, "!" twist ch2, both electric lime. All state-change keys land ON
# the camera-cut frame; never two camera states on one frame (051 lesson).
# X-bands: chapter N at X0=(N-1)*100; stage at X0, illu A at X0+40,
# illu B at X0+80. All object names prefixed C{NN}_ (nerds via
# C.make_nerd with tags C01A, C01B, C02A, ...).
import math

import bpy

import common as C

SHOTS = [
    (1, 420, "ch1-stage-hall-of-mirrors"),
    (421, 780, "ch1-illu-casefiles-2v1-diary"),
    (781, 1080, "ch1-stage-mirror-payoff-brain"),
    (1081, 1500, "ch2-stage-puppet-theater"),
    (1501, 1980, "ch2-illu-puppets-1in3-1in5"),
    (1981, 2280, "ch2-illu-stringbeads-28v48"),
    (2281, 2640, "ch3-stage-string-board"),
    (2641, 3060, "ch3-illu-evidence-cards-100"),
    (3061, 3450, "ch3-illu-casefiles-mean-median-mode"),
    (3451, 3720, "ch4-stage-toy-theater"),
    (3721, 4080, "ch4-illu-peek-stage-blocktowers"),
    (4081, 4530, "ch4-illu-puppet-minds"),
    (4531, 4860, "ch5-stage-interrogation"),
    (4861, 5220, "ch5-illu-three-jobs"),
    (5221, 5670, "ch5-illu-brain-clocks"),
]


def _pal(prefix):
    """This video's palette, per chapter: charcoal + electric lime + cream."""
    return {
        "char": C.mat(prefix + "_Charcoal", (0.07, 0.07, 0.09), 0.9),
        "char2": C.mat(prefix + "_Charcoal2", (0.14, 0.14, 0.17), 0.9),
        "lime": C.mat(prefix + "_Lime", (0.62, 0.95, 0.12), 0.55,
                      emit=(0.55, 0.9, 0.1), emit_strength=0.9),
        "lime_dim": C.mat(prefix + "_LimeDim", (0.38, 0.58, 0.10), 0.7),
        "cream": C.mat(prefix + "_Cream", (0.94, 0.89, 0.76), 0.85),
        "cream_dark": C.mat(prefix + "_CreamDark", (0.75, 0.69, 0.55), 0.85),
        "mirror": C.mat(prefix + "_Mirror", (0.82, 0.86, 0.84), 0.12),
    }


def _room(X0, tag, P):
    """Detective-office room: charcoal floor + walls, lime fill light."""
    C.box(f"{tag}_Floor", (X0, 0, -0.1), (8, 6, 0.1), P["char2"])
    C.box(f"{tag}_Wall", (X0, -5, 3.0), (8, 0.15, 3.0), P["char"])
    C.box(f"{tag}_WallL", (X0 - 7.5, 0, 3.0), (0.15, 6, 3.0), P["char"])
    # lime accent strip along the front edge of the floor (no void)
    C.box(f"{tag}_FloorStrip", (X0, 2.6, 0.02), (6.0, 0.03, 0.08), P["lime"])
    C.point_light(f"{tag}_Fill", (X0, 3.0, 5.0), 320, color=(0.75, 1.0, 0.45))
    C.point_light(f"{tag}_Warm", (X0, -1.0, 4.0), 150, color=(1.0, 0.82, 0.55))


def _illus(X0, tag, P):
    """Illustration set: charcoal floor + tall charcoal backdrop, lime light."""
    C.box(f"{tag}_Floor", (X0, 0, -0.1), (10, 6, 0.1), P["char2"])
    C.box(f"{tag}_Back", (X0, -2.5, 3.5), (9, 0.15, 3.5), P["char"])
    # wall panels + lime floor strip so the backdrop never reads as void
    # NOTE: C.box takes half-extents (cube scale), so panel dims are halved
    # and y sits proud of the back-wall face (-2.35)
    C.box(f"{tag}_PanelL", (X0 - 4.2, -2.32, 2.5), (0.7, 0.02, 1.1), P["char2"])
    C.box(f"{tag}_PanelR", (X0 + 4.2, -2.32, 2.5), (0.7, 0.02, 1.1), P["char2"])
    C.box(f"{tag}_FloorStrip", (X0, 2.6, 0.02), (8.0, 0.03, 0.08), P["lime"])
    C.point_light(f"{tag}_Light", (X0, 4.0, 5.0), 420, color=(0.8, 1.0, 0.5))
    C.point_light(f"{tag}_Warm", (X0 - 3.5, 3.5, 3.0), 150, color=(1.0, 0.82, 0.55))
    C.point_light(f"{tag}_Warm2", (X0 + 3.5, 3.5, 3.0), 120, color=(1.0, 0.82, 0.55))


def _mini(tag, x, y, z, s, body_mat, P):
    """Small standing figure (legs + capsule body + round head), ~2.2*s tall."""
    C.capsule(f"{tag}_LegL", (x - 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, P["char"])
    C.capsule(f"{tag}_LegR", (x + 0.14 * s, y, z + 0.28 * s), (0, 0, 0),
              0.11 * s, 0.35 * s, P["char"])
    C.capsule(f"{tag}_Body", (x, y, z + 0.95 * s), (0, 0, 0),
              0.26 * s, 0.65 * s, body_mat)
    C.sphere(f"{tag}_Head", (x, y, z + 1.85 * s),
             (0.33 * s, 0.30 * s, 0.33 * s), P["cream"], seg=20)


def _stack(tag, x, y, z0, n, P, file_h=0.5):
    """Stack of n case files (cream boxes with a lime label stripe)."""
    for i in range(n):
        C.rbox(f"{tag}_File{i}", (x, y, z0 + file_h / 2 + i * file_h),
               (1.7, 1.1, file_h * 0.9), P["cream"], bevel=0.03)
        C.box(f"{tag}_Label{i}", (x, y + 0.56, z0 + file_h / 2 + i * file_h),
              (0.5, 0.02, 0.08), P["lime"])


def _string_xy(tag, x1, y, z1, x2, z2, P):
    """Glowing lime string across a vertical board (XY plane, facing +Y)."""
    dx, dz = x2 - x1, z2 - z1
    L = (dx * dx + dz * dz) ** 0.5
    o = C.box(tag, ((x1 + x2) / 2, y, (z1 + z2) / 2), (L / 2, 0.02, 0.02), P["lime"])
    o.rotation_euler = (0, 0, math.atan2(dz, dx))
    return o


def _hang_string(tag, x, y, z_top, z_bot, P):
    """Vertical glowing string (puppet string)."""
    return C.cylinder(tag, (x, y, (z_top + z_bot) / 2), (0, 0, 0),
                      0.02, z_top - z_bot, P["lime"])


def _cam(ctx, fa, fb, locA, locB, tgt):
    ctx.cam_key(fa, locA, tgt, "LINEAR")
    ctx.cam_key(fb, locB, tgt, "CONSTANT")


def _face_cam(obj, cam):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"


def _mirror(tag, x, y, z, w, h, P):
    """Tall mirror: charcoal slab + pale glass pane filling the frame.
    NOTE: C.box takes half-extents, so glass dims are w/2, h/2."""
    C.rbox(f"{tag}_Frame", (x, y, z), (w, 0.14, h), P["char2"], bevel=0.04)
    C.box(f"{tag}_Glass", (x, y + 0.09, z), (w / 2 - 0.08, 0.03, h / 2 - 0.08), P["mirror"])
    # lime trim on the top edge so each mirror reads as a rectangle
    C.box(f"{tag}_Trim", (x, y + 0.1, z + h / 2 - 0.02), (w / 2, 0.03, 0.06), P["lime"])


def build(ctx):
    P1 = _pal("C01")
    P2 = _pal("C02")
    P3 = _pal("C03")
    P4 = _pal("C04")
    P5 = _pal("C05")

    # ================= CHAPTER 1 (x=0): HALL OF MIRRORS =================
    _room(0, "C01S", P1)
    # detective desk: charcoal top, lime lamp, cream papers, open diary
    C.rbox("C01S_Desk", (-0.5, -2.6, 0.8), (3.4, 1.2, 0.14), P1["char2"])
    for dx, dy in ((-1.5, -0.5), (1.5, -0.5), (-1.5, 0.5), (1.5, 0.5)):
        C.box(f"C01S_DeskLeg{dx}{dy}", (-0.5 + dx, -2.6 + dy, 0.4),
              (0.07, 0.07, 0.4), P1["char"])
    C.rbox("C01S_Paper1", (-1.2, -2.6, 0.92), (0.8, 0.6, 0.03), P1["cream"])
    C.rbox("C01S_Paper2", (-0.7, -2.5, 0.97), (0.8, 0.6, 0.03), P1["cream_dark"])
    C.cylinder("C01S_LampBase", (1.2, -2.8, 1.1), (0, 0, 0), 0.14, 0.5, P1["char"])
    C.cone("C01S_LampShade", (1.2, -2.8, 1.55), (0, 0, 0), 0.32, 0.4, P1["lime"])
    C.point_light("C01S_LampLight", (1.2, -2.4, 1.9), 220, color=(0.7, 1.0, 0.3))
    # rug + pinned notes on the wall so the room is not a void
    C.rbox("C01S_Rug", (0, 1.6, 0.03), (2.6, 1.8, 0.05), P1["cream_dark"])
    C.rbox("C01S_PinNote1", (-3.85, -4.8, 2.2), (0.35, 0.03, 0.45), P1["cream"])
    C.rbox("C01S_PinNote2", (-3.85, -4.8, 2.85), (0.35, 0.03, 0.45), P1["cream_dark"])
    C.box("C01S_PinString", (-3.85, -4.8, 2.52), (0.03, 0.02, 0.2), P1["lime"])
    # THREE MIRRORS on the back wall — each holds an EXPLICIT mini-diorama
    # (geometry, not reflective material) telling a different story, filling
    # the whole glass so no mirror ever reads as an empty grey panel.
    _mirror("C01S_MirL", -2.7, -4.85, 2.6, 1.5, 3.4, P1)
    _mirror("C01S_MirC", 0.0, -4.85, 2.6, 1.5, 3.4, P1)
    _mirror("C01S_MirR", 2.7, -4.85, 2.6, 1.5, 3.4, P1)
    # mirror 1: a nerd LYING AWAKE in bed (wide eyes, lime blanket, moon)
    C.rbox("C01S_MirLBed", (-2.7, -4.5, 1.05), (1.2, 0.35, 0.22), P1["cream_dark"])
    C.rbox("C01S_MirLPillow", (-3.15, -4.5, 1.25), (0.3, 0.3, 0.12), P1["cream"])
    C.sphere("C01S_MirLHead", (-3.05, -4.5, 1.35), (0.26, 0.26, 0.26), P1["cream"], seg=16)
    C.sphere("C01S_MirLEyeL", (-3.12, -4.28, 1.42), (0.04, 0.04, 0.04), P1["char"], seg=8)
    C.sphere("C01S_MirLEyeR", (-2.98, -4.28, 1.42), (0.04, 0.04, 0.04), P1["char"], seg=8)
    C.capsule("C01S_MirLBody", (-2.55, -4.5, 1.3), (0, math.radians(90), 0),
              0.2, 0.5, P1["cream"])
    C.rbox("C01S_MirLBlanket", (-2.35, -4.5, 1.35), (0.5, 0.32, 0.12), P1["lime"])
    C.sphere("C01S_MirLMoon", (-2.2, -4.5, 3.6), (0.18, 0.18, 0.18), P1["lime"], seg=12)
    # mirror 2: an OPEN DIARY page with the "2 lies" tally (2 ticks + slash)
    C.rbox("C01S_MirCDiaryL", (-0.35, -4.5, 2.2), (0.65, 0.04, 1.9), P1["cream"])
    C.rbox("C01S_MirCDiaryR", (0.35, -4.5, 2.2), (0.65, 0.04, 1.9), P1["cream_dark"])
    for i, dx in enumerate((-0.5, -0.35, -0.2)):
        C.sphere(f"C01S_MirCDot{i}", (dx, -4.46, 2.9),
                 (0.06, 0.06, 0.06), P1["lime"], seg=8)
    C.box("C01S_MirCTick1", (0.25, -4.46, 2.4), (0.03, 0.015, 0.15), P1["lime"])
    C.box("C01S_MirCTick2", (0.45, -4.46, 2.4), (0.03, 0.015, 0.15), P1["lime"])
    _slash = C.box("C01S_MirCSlash", (0.35, -4.46, 2.4), (0.03, 0.015, 0.21), P1["lime"])
    _slash.rotation_euler = (0, 0, math.radians(35))
    _pencil = C.cylinder("C01S_MirCPencil", (0, -4.5, 1.15), (0, math.radians(90), 0),
                         0.03, 0.9, P1["lime"])
    # mirror 3: a MINI PUPPET THEATER (posts + bar + curtains + hanging puppet)
    C.box("C01S_MirRPostL", (2.25, -4.5, 2.1), (0.04, 0.04, 0.9), P1["char2"])
    C.box("C01S_MirRPostR", (3.15, -4.5, 2.1), (0.04, 0.04, 0.9), P1["char2"])
    C.box("C01S_MirRBar", (2.7, -4.5, 3.0), (0.5, 0.04, 0.04), P1["char2"])
    C.rbox("C01S_MirRCurtL", (2.32, -4.5, 2.7), (0.15, 0.04, 0.6), P1["cream_dark"])
    C.rbox("C01S_MirRCurtR", (3.08, -4.5, 2.7), (0.15, 0.04, 0.6), P1["cream_dark"])
    C.box("C01S_MirRStage", (2.7, -4.5, 1.25), (1.0, 0.3, 0.08), P1["char2"])
    C.sphere("C01S_MirRPupHead", (2.7, -4.5, 2.0), (0.18, 0.18, 0.18), P1["cream"], seg=14)
    C.capsule("C01S_MirRPupBody", (2.7, -4.5, 1.55), (0, 0, 0),
              0.14, 0.3, P1["lime"])
    C.cylinder("C01S_MirRStr1", (2.55, -4.5, 2.6), (0, 0, 0), 0.015, 0.85, P1["lime"])
    C.cylinder("C01S_MirRStr2", (2.85, -4.5, 2.6), (0, 0, 0), 0.015, 0.85, P1["lime"])
    C.sphere("C01S_MirRStar", (2.7, -4.5, 3.6), (0.15, 0.15, 0.15), P1["lime"], seg=10)
    # payoff props on the stage: lime brain + charcoal mask slipping off a stand
    C.cylinder("C01S_BrainStand", (-2.4, -2.0, 0.7), (0, 0, 0), 0.35, 1.4, P1["char2"])
    C.sphere("C01S_Brain", (-2.4, -2.0, 1.9), (0.55, 0.5, 0.45), P1["lime"], seg=24)
    C.cylinder("C01S_MaskStand", (2.5, -1.5, 0.7), (0, 0, 0), 0.08, 1.4, P1["char2"])
    _mask = C.sphere("C01S_Mask", (2.5, -1.5, 1.7), (0.7, 0.22, 0.5), P1["char2"], seg=24)
    _mask.rotation_euler = (0, 0, math.radians(-25))
    C.sphere("C01S_MaskEyeL", (2.3, -1.35, 1.8), (0.07, 0.07, 0.07), P1["lime"], seg=10)
    C.sphere("C01S_MaskEyeR", (2.7, -1.35, 1.72), (0.07, 0.07, 0.07), P1["lime"], seg=10)

    # --- illu A (x=40): case-file stacks — students 6 files, community 3 ---
    _illus(40, "C01A", P1)
    C.rbox("C01A_Desk", (40, 0, 0.8), (7.5, 1.6, 0.16), P1["char2"])
    _stack("C01A_Stu", 42.0, 0, 0.9, 6, P1)
    _stack("C01A_Com", 38.0, 0, 0.9, 3, P1)
    # open diary on the desk: the numbers are a diary, not a guess
    C.rbox("C01A_DiaryL", (39.2, 0.9, 0.95), (1.0, 0.5, 0.1), P1["cream"])
    C.rbox("C01A_DiaryR", (40.3, 0.9, 0.95), (1.0, 0.5, 0.1), P1["cream"])
    for i, dx in enumerate((-0.3, 0.0, 0.3)):
        C.sphere(f"C01A_DiaryDot{i}", (39.2 + dx, 0.9, 1.05),
                 (0.07, 0.07, 0.07), P1["lime"], seg=10)
        C.sphere(f"C01A_DiaryDotR{i}", (40.3 + dx, 0.9, 1.05),
                 (0.07, 0.07, 0.07), P1["lime"], seg=10)
    # lime magnifier leaning on the desk
    _mag = C.torus("C01A_Magn", (43.6, 0.5, 1.5), P1["lime"], major=0.4, minor=0.06)
    _mag.rotation_euler = (math.radians(90), 0, math.radians(20))
    C.cylinder("C01A_MagnHandle", (43.9, 0.5, 1.0), (0, 0, math.radians(20)),
               0.05, 0.6, P1["char2"])
    # warm desk lamp at the back corner so the illustration is not a void
    C.cylinder("C01A_LampBase", (43.5, -0.9, 1.1), (0, 0, 0), 0.14, 0.5, P1["char"])
    C.cone("C01A_LampShade", (43.5, -0.9, 1.55), (0, 0, 0), 0.32, 0.4, P1["cream"])
    C.point_light("C01A_WarmLamp", (43.5, -0.5, 1.9), 120, color=(1.0, 0.82, 0.55))

    # --- nerds ch1: C01A hook stage, C01B mirror payoff ---
    nerd1a = C.make_nerd("C01A", (0, 0.3, 0))
    nerd1b = C.make_nerd("C01B", (0.6, 0.3, 0))
    ctx.standing(nerd1a, 1, 0, 0.3)
    ctx.standing(nerd1a, 420, 0, 0.3)
    ctx.park(nerd1a, 421, 0)
    ctx.park(nerd1b, 1, 0)
    ctx.park(nerd1b, 780, 0)
    ctx.standing(nerd1b, 781, 0.6, 0.3)
    ctx.standing(nerd1b, 1080, 0.6, 0.3)
    ctx.park(nerd1b, 1081, 0)
    ctx.lip(nerd1a, 1, 420)
    ctx.lip(nerd1b, 781, 1080)
    C.key(nerd1a["head"], "rotation_euler", 1, (math.radians(-8), 0, 0))
    C.key(nerd1a["head"], "rotation_euler", 420, (math.radians(-8), 0, 0))
    C.key(nerd1b["head"], "rotation_euler", 781, (math.radians(-8), 0, 0))
    C.key(nerd1b["head"], "rotation_euler", 1080, (math.radians(-8), 0, 0))

    # --- pop-up "?" (lime) at the hook ---
    qmark = C.text_popup("C01_QMark", "?", (1.6, 0.8, 3.5), P1["lime"], size=1.4)
    _face_cam(qmark, ctx.cam)
    C.key(qmark, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(qmark, ctx.word_frame("twice", 60), 420)

    # --- cameras ch1 (off-center targets, varied heights) ---
    _cam(ctx, 1, 420, (3.2, 9.6, 4.6), (2.6, 7.2, 4.0), (-0.3, -1.0, 2.1))
    _cam(ctx, 421, 780, (41.5, 13.0, 3.4), (41.0, 9.6, 3.0), (40, 0, 2.0))
    _cam(ctx, 781, 1080, (1.4, 7.4, 3.9), (1.0, 5.6, 3.4), (0, -3.5, 2.2))

    # ================= CHAPTER 2 (x=100): PUPPET THEATER =================
    _room(100, "C02S", P2)
    # theater stage: lime footlights, charcoal curtains with lime tie-backs
    for i, x in enumerate((97.6, 98.8, 100.0, 101.2, 102.4)):
        C.sphere(f"C02S_Foot{i}", (x, 1.6, 0.15), (0.12, 0.12, 0.12), P2["lime"], seg=10)
    C.rbox("C02S_CurtL", (96.6, -4.7, 3.0), (1.0, 0.3, 5.0), P2["char2"])
    C.rbox("C02S_CurtR", (103.4, -4.7, 3.0), (1.0, 0.3, 5.0), P2["char2"])
    C.box("C02S_CurtTieL", (97.2, -4.5, 1.6), (0.3, 0.06, 0.12), P2["lime"])
    C.box("C02S_CurtTieR", (102.8, -4.5, 1.6), (0.3, 0.06, 0.12), P2["lime"])
    C.rbox("C02S_TopBar", (100, -4.7, 5.6), (7.0, 0.3, 0.3), P2["char2"])
    # glowing lime halo on the back wall behind the presenter (theater cue)
    C.cylinder("C02S_Halo", (100, -4.85, 3.4), (math.radians(90), 0, 0),
               1.1, 0.06, P2["lime"])
    # warm side lamp so the stage is never a black void
    C.cylinder("C02S_LampPole", (96.5, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P2["char"])
    C.cone("C02S_LampShade", (96.5, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P2["cream"])
    C.point_light("C02S_WarmLamp", (96.5, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))
    # two puppets hanging at the sides, glowing lime strings, cream bodies
    # so they read against the dark backdrop
    for tag, x in (("C02S_PupL", 97.5), ("C02S_PupR", 102.5)):
        _mini(tag, x, -1.5, 0.9, 0.95, P2["cream"], P2)
        _hang_string(f"{tag}_Str1", x - 0.2, -1.5, 5.6, 0.9 + 1.85 * 0.95 + 0.3, P2)
        _hang_string(f"{tag}_Str2", x + 0.2, -1.5, 5.6, 0.9 + 1.85 * 0.95 + 0.3, P2)

    # --- illu A (x=140): puppets on strings — 3 (students) vs 5 (community) ---
    # students (3) screen-left, community (5) screen-right: narration order
    _illus(140, "C02A", P2)
    C.rbox("C02A_Bar1", (143.6, 0, 4.6), (3.4, 0.25, 0.25), P2["char2"])
    C.rbox("C02A_Bar2", (138.3, 0, 4.6), (4.6, 0.25, 0.25), P2["char2"])
    for i, x in enumerate((142.4, 143.6, 144.8)):
        liar = (i == 1)
        _mini(f"C02A_Stu{i}", x, 0, 0.24, 1.0,
              P2["lime"] if liar else P2["cream"], P2)
        mat = P2["lime"] if liar else P2["cream_dark"]
        _hang_string(f"C02A_StuStr{i}a", x - 0.2, 0, 4.6, 0.24 + 1.85 + 0.3, P2)
        _hang_string(f"C02A_StuStr{i}b", x + 0.2, 0, 4.6, 0.24 + 1.85 + 0.3, P2)
    for i, x in enumerate((136.6, 137.45, 138.3, 139.15, 140.0)):
        liar = (i == 2)
        _mini(f"C02A_Com{i}", x, 0, 0.24, 1.0,
              P2["lime"] if liar else P2["cream"], P2)
        _hang_string(f"C02A_ComStr{i}a", x - 0.2, 0, 4.6, 0.24 + 1.85 + 0.3, P2)
        _hang_string(f"C02A_ComStr{i}b", x + 0.2, 0, 4.6, 0.24 + 1.85 + 0.3, P2)
    # lime dot marks the liar puppet in each group
    C.sphere("C02A_LiarDot1", (143.6, 0, 2.95), (0.18, 0.18, 0.18), P2["lime"], seg=12)
    C.sphere("C02A_LiarDot2", (138.3, 0, 2.95), (0.18, 0.18, 0.18), P2["lime"], seg=12)

    # --- illu B (x=180): beads on strings — 3 lime of 10 vs 5 lime of 10 ---
    _illus(180, "C02B", P2)
    C.rbox("C02B_Bar1", (180, 0, 5.0), (7.2, 0.25, 0.25), P2["char2"])
    C.rbox("C02B_Bar2", (180, 0, 3.0), (7.2, 0.25, 0.25), P2["char2"])
    for i in range(10):
        x = 177.0 + i * 0.66
        C.cylinder(f"C02B_StrF{i}", (x, 0, 4.2), (0, 0, 0), 0.02, 1.6, P2["cream_dark"])
        C.sphere(f"C02B_Friend{i}", (x, 0, 3.38), (0.28, 0.28, 0.28),
                 P2["lime"] if i < 3 else P2["cream"], seg=16)
        C.cylinder(f"C02B_StrA{i}", (x, 0, 2.2), (0, 0, 0), 0.02, 1.6, P2["cream_dark"])
        C.sphere(f"C02B_Acq{i}", (x, 0, 1.38), (0.28, 0.28, 0.28),
                 P2["lime"] if i < 5 else P2["cream"], seg=16)

    nerd2 = C.make_nerd("C02A", (100, 0.3, 0))
    ctx.park(nerd2, 1, 100)
    ctx.park(nerd2, 1080, 100)
    ctx.standing(nerd2, 1081, 100, 0.3)
    ctx.standing(nerd2, 1500, 100, 0.3)
    ctx.park(nerd2, 1501, 100)
    ctx.lip(nerd2, 1081, 1500)
    C.key(nerd2["head"], "rotation_euler", 1081, (math.radians(-8), 0, 0))
    C.key(nerd2["head"], "rotation_euler", 1500, (math.radians(-8), 0, 0))

    # --- pop-up "!" (lime) at the twist ---
    bang = C.text_popup("C02_Bang", "!", (180, 1.2, 4.3), P2["lime"], size=1.2)
    _face_cam(bang, ctx.cam)
    C.key(bang, "scale", 1, (0.001, 0.001, 0.001))
    ctx.pop(bang, ctx.word_frame("twist", 2260), 2280)

    _cam(ctx, 1081, 1500, (103.7, 11.0, 3.6), (103.0, 8.6, 3.2), (100, -1.0, 2.2))
    _cam(ctx, 1501, 1980, (140, 13.5, 4.6), (140, 9.8, 3.8), (141, 0, 2.4))
    _cam(ctx, 1981, 2280, (178.5, 12.5, 4.8), (179.0, 9.2, 4.0), (180, 0, 2.6))

    # ================= CHAPTER 3 (x=200): STRING BOARD =================
    _room(200, "C03S", P3)
    # detective string board: cream cards pinned on charcoal, lime strings
    C.rbox("C03S_Board", (200, -4.8, 2.8), (5.0, 0.14, 3.4), P3["char2"])
    _pins = [(198.2, 3.7), (199.2, 2.9), (200.2, 3.9), (201.2, 2.7), (201.8, 3.8)]
    for i, (x, z) in enumerate(_pins):
        C.rbox(f"C03S_Card{i}", (x, -4.7, z), (0.7, 0.06, 0.9), P3["cream"])
        C.sphere(f"C03S_Pin{i}", (x, -4.62, z + 0.3), (0.07, 0.07, 0.07), P3["lime"], seg=10)
    _string_xy("C03S_Str1", 198.2, -4.65, 3.7, 199.2, 2.9, P3)
    _string_xy("C03S_Str2", 199.2, -4.65, 2.9, 200.2, 3.9, P3)
    _string_xy("C03S_Str3", 200.2, -4.65, 3.9, 201.2, 2.7, P3)
    _string_xy("C03S_Str4", 201.2, -4.65, 2.7, 201.8, 3.8, P3)
    # desk with case files + lime lamp
    C.rbox("C03S_Desk", (197.2, -3.4, 0.8), (2.0, 1.0, 0.12), P3["char2"])
    for dx, dy in ((-0.9, -0.4), (0.9, -0.4), (-0.9, 0.4), (0.9, 0.4)):
        C.box(f"C03S_DeskLeg{dx}{dy}", (197.2 + dx, -3.4 + dy, 0.4),
              (0.06, 0.06, 0.4), P3["char"])
    _stack("C03S_Files", 197.2, -3.4, 0.9, 3, P3, file_h=0.35)
    C.cylinder("C03S_LampBase", (202.9, -3.9, 1.0), (0, 0, 0), 0.15, 0.5, P3["char"])
    C.cone("C03S_LampShade", (202.9, -3.9, 1.45), (0, 0, 0), 0.32, 0.4, P3["lime"])
    C.point_light("C03S_LampLight", (202.9, -3.4, 1.8), 200, color=(0.7, 1.0, 0.3))
    # rug + pinned photos beside the board so the room is not a void
    C.rbox("C03S_Rug", (200, 1.6, 0.03), (2.6, 1.8, 0.05), P3["cream_dark"])
    C.rbox("C03S_Photo1", (196.3, -4.8, 2.5), (0.6, 0.03, 0.8), P3["cream"])
    C.rbox("C03S_Photo2", (196.3, -4.8, 3.4), (0.6, 0.03, 0.8), P3["cream_dark"])
    C.sphere("C03S_PhotoPin1", (196.3, -4.78, 2.85), (0.06, 0.06, 0.06), P3["lime"], seg=8)

    # --- illu A (x=240): 100 evidence cards on the wall ---
    _illus(240, "C03A", P3)
    C.point_light("C03A_Front", (240, 2.5, 3.2), 350, color=(1.0, 0.95, 0.85))
    for j in range(10):
        for i in range(10):
            n = j * 10 + i
            x = 240 - 2.79 + i * 0.62
            z = 0.75 + j * 0.58
            if n >= 95:
                # heavy liars: lime frame clearly bigger than the card
                C.box(f"C03A_Frame{n}", (x, -2.32, z), (0.35, 0.02, 0.42), P3["lime"])
            C.box(f"C03A_Card{n}", (x, -2.28, z), (0.26, 0.03, 0.25), P3["cream"])
            if 60 <= n < 95:
                C.sphere(f"C03A_Dot{n}", (x, -2.24, z), (0.09, 0.09, 0.09),
                         P3["lime_dim"], seg=10)

    # --- illu B (x=280): case-file stacks — mean 6, median 3, mode 0 ---
    _illus(280, "C03B", P3)
    C.rbox("C03B_Desk", (280, 0, 0.8), (7.5, 1.6, 0.16), P3["char2"])
    _stack("C03B_Mean", 282.7, 0, 0.9, 6, P3)
    _stack("C03B_Median", 280.0, 0, 0.9, 3, P3)
    # mode = zero: an empty outline where the stack would be (lime frame)
    C.box("C03B_ModeFrame", (277.3, 0, 1.05), (0.9, 0.55, 0.06), P3["lime"])
    C.box("C03B_ModeHole", (277.3, 0, 1.05), (0.7, 0.45, 0.07), P3["char"])
    # lime magnifier over the empty mode spot
    _mag3 = C.torus("C03B_Magn", (277.3, 0.6, 2.2), P3["lime"], major=0.4, minor=0.06)
    _mag3.rotation_euler = (math.radians(90), 0, 0)

    nerd3 = C.make_nerd("C03A", (200, 0.3, 0))
    ctx.park(nerd3, 1, 200)
    ctx.park(nerd3, 2280, 200)
    ctx.standing(nerd3, 2281, 200, 0.3)
    ctx.standing(nerd3, 2640, 200, 0.3)
    ctx.park(nerd3, 2641, 200)
    ctx.lip(nerd3, 2281, 2640)
    C.key(nerd3["head"], "rotation_euler", 2281, (math.radians(-8), 0, 0))
    C.key(nerd3["head"], "rotation_euler", 2640, (math.radians(-8), 0, 0))

    _cam(ctx, 2281, 2640, (203.2, 10.0, 5.0), (202.4, 7.4, 4.4), (199.5, -1.0, 2.1))
    _cam(ctx, 2641, 3060, (240, 14.5, 4.4), (240, 10.4, 3.8), (240, -1.0, 3.0))
    _cam(ctx, 3061, 3450, (280, 13.0, 4.0), (280, 9.6, 3.5), (279.0, 0, 2.0))

    # ================= CHAPTER 4 (x=300): TOY THEATER =================
    _room(300, "C04S", P4)
    # toy chest + blocks in palette colors, mini puppet stage at the back
    C.rbox("C04S_Chest", (297.8, -3.2, 0.5), (2.2, 1.0, 1.0), P4["char2"])
    C.box("C04S_ChestTrim", (297.8, -2.68, 0.85), (1.1, 0.03, 0.08), P4["lime"])
    C.rbox("C04S_Block1", (298.4, -2.6, 0.28), (0.55, 0.55, 0.55), P4["cream"])
    C.rbox("C04S_Block2", (299.1, -2.9, 0.28), (0.55, 0.55, 0.55), P4["lime_dim"])
    C.rbox("C04S_Block3", (298.75, -2.75, 0.85), (0.55, 0.55, 0.55), P4["char2"])
    C.sphere("C04S_Ball", (301.6, -2.4, 0.4), (0.4, 0.4, 0.4), P4["lime"], seg=20)
    # warm floor lamp + toy shelf so the room is not a void
    C.cylinder("C04S_LampPole", (303.5, 2.2, 1.0), (0, 0, 0), 0.06, 2.0, P4["char"])
    C.cone("C04S_LampShade", (303.5, 2.2, 2.1), (0, 0, 0), 0.35, 0.4, P4["cream"])
    C.point_light("C04S_WarmLamp", (303.5, 2.2, 1.8), 120, color=(1.0, 0.82, 0.55))
    C.box("C04S_Shelf", (303.6, -4.9, 2.2), (1.6, 0.1, 0.08), P4["char2"])
    C.rbox("C04S_ShelfToy1", (303.2, -4.85, 2.5), (0.4, 0.3, 0.4), P4["cream"])
    C.sphere("C04S_ShelfToy2", (304.0, -4.85, 2.5), (0.22, 0.22, 0.22), P4["lime"], seg=12)
    # mini puppet stage frame (posts + top bar + cream curtain panels)
    C.box("C04S_StagePostL", (298.6, -4.7, 2.0), (0.09, 0.09, 2.0), P4["char2"])
    C.box("C04S_StagePostR", (301.4, -4.7, 2.0), (0.09, 0.09, 2.0), P4["char2"])
    C.box("C04S_StageTop", (300, -4.7, 4.0), (1.6, 0.18, 0.3), P4["char2"])
    C.rbox("C04S_CurtL", (298.9, -4.6, 3.0), (0.5, 0.1, 2.0), P4["cream_dark"])
    C.rbox("C04S_CurtR", (301.1, -4.6, 3.0), (0.5, 0.1, 2.0), P4["cream_dark"])

    # --- illu A (x=340): peek test on a puppet stage + block towers 25/50/80 ---
    C.box("C04A_Floor", (340, 0, -0.1), (10, 6, 0.1), P4["char2"])
    C.box("C04A_Back", (340, -2.5, 3.5), (9, 0.15, 3.5), P4["char"])
    C.point_light("C04A_Light", (340, 4.0, 5.0), 420, color=(0.8, 1.0, 0.5))
    # charcoal door the researcher leaves through
    C.rbox("C04A_Door", (336.5, -2.35, 1.6), (1.6, 0.12, 3.2), P4["char2"])
    C.sphere("C04A_Knob", (337.1, -2.25, 1.6), (0.08, 0.08, 0.08), P4["lime"], seg=10)
    # block towers: 1 cube (25), 2 cubes (50), 3 + half cube (80), in
    # narration order left-to-right (25, 50, 80)
    C.rbox("C04A_Tow25a", (341.4, -1.8, 0.62), (1.0, 0.9, 1.25), P4["cream"])
    C.rbox("C04A_Tow50a", (340.0, -1.8, 0.62), (1.0, 0.9, 1.25), P4["cream"])
    C.rbox("C04A_Tow50b", (340.0, -1.8, 1.87), (1.0, 0.9, 1.25), P4["lime_dim"])
    C.rbox("C04A_Tow80a", (338.6, -1.8, 0.62), (1.0, 0.9, 1.25), P4["cream"])
    C.rbox("C04A_Tow80b", (338.6, -1.8, 1.87), (1.0, 0.9, 1.25), P4["lime_dim"])
    C.rbox("C04A_Tow80c", (338.6, -1.8, 3.12), (1.0, 0.9, 1.25), P4["cream"])
    C.rbox("C04A_Tow80d", (338.6, -1.8, 3.98), (1.0, 0.9, 0.5), P4["lime"])
    # toy table with the forbidden lime toy
    C.rbox("C04A_Table", (340, 0.6, 1.0), (2.6, 1.2, 0.14), P4["char2"])
    for dx, dy in ((-1.2, -0.5), (1.2, -0.5), (-1.2, 0.5), (1.2, 0.5)):
        C.box(f"C04A_TableLeg{dx}{dy}", (340 + dx, 0.6 + dy, 0.5),
              (0.07, 0.07, 0.5), P4["char2"])
    C.sphere("C04A_Toy", (340, 0.6, 1.45), (0.35, 0.35, 0.35), P4["lime"], seg=20)
    C.rbox("C04A_ToyBlock", (340.7, 0.6, 1.3), (0.4, 0.4, 0.4), P4["cream"])
    # researcher puppet (back turned, leaving) + child puppet (facing us)
    researcher = C.make_nerd("C04R", (342.8, -1.2, 0))
    researcher["root"].rotation_euler = (0, 0, math.radians(180))
    researcher["root"].scale = (0.8, 0.8, 0.8)
    child = C.make_nerd("C04K", (337.4, 1.4, 0))
    child["root"].scale = (0.55, 0.55, 0.55)

    # --- illu B (x=380): theory of mind — two puppets, two different thoughts ---
    _illus(380, "C04B", P4)
    C.rbox("C04B_Bar", (380, 0, 5.2), (7.0, 0.25, 0.25), P4["char2"])
    _mini("C04B_FigL", 377.0, 0, 0, 1.3, P4["cream"], P4)
    _mini("C04B_FigR", 383.0, 0, 0, 1.3, P4["cream"], P4)
    _hang_string("C04B_StrL1", 376.8, 0, 5.2, 1.3 * 1.85 + 0.3, P4)
    _hang_string("C04B_StrL2", 377.2, 0, 5.2, 1.3 * 1.85 + 0.3, P4)
    _hang_string("C04B_StrR1", 382.8, 0, 5.2, 1.3 * 1.85 + 0.3, P4)
    _hang_string("C04B_StrR2", 383.2, 0, 5.2, 1.3 * 1.85 + 0.3, P4)
    # thought bubbles float up-and-sideways from each puppet: left thinks
    # TOY (lime ball), right thinks BOOK (cream). Contents sit PROUD of the
    # bubble front so they read (inside = invisible).
    for tag, x, bx, obj in (("C04B_BubL", 377.0, 376.1, "toy"),
                            ("C04B_BubR", 383.0, 383.9, "book")):
        C.sphere(f"{tag}_Dot1", ((x + bx) / 2 - 0.15, 0.25, 3.8), (0.12, 0.12, 0.12), P4["cream"], seg=10)
        C.sphere(f"{tag}_Dot2", ((x + bx) / 2 + 0.1, 0.25, 4.15), (0.18, 0.18, 0.18), P4["cream"], seg=10)
        C.sphere(f"{tag}_Ball", (bx, 0.3, 4.5), (0.55, 0.55, 0.55), P4["cream"], seg=20)
        if obj == "toy":
            C.sphere(f"{tag}_Toy", (bx, 0.75, 4.5), (0.3, 0.3, 0.3), P4["lime"], seg=16)
        else:
            C.rbox(f"{tag}_Book", (bx, 0.7, 4.5), (0.55, 0.3, 0.7), P4["cream_dark"])

    nerd4 = C.make_nerd("C04A", (300, 0.3, 0))
    ctx.park(nerd4, 1, 300)
    ctx.park(nerd4, 3450, 300)
    ctx.standing(nerd4, 3451, 300, 0.3)
    ctx.standing(nerd4, 3720, 300, 0.3)
    ctx.park(nerd4, 3721, 300)
    ctx.lip(nerd4, 3451, 3720)
    C.key(nerd4["head"], "rotation_euler", 3451, (math.radians(-8), 0, 0))
    C.key(nerd4["head"], "rotation_euler", 3720, (math.radians(-8), 0, 0))

    _cam(ctx, 3451, 3720, (298.0, 7.8, 3.8), (298.8, 6.2, 3.3), (299.5, -2.5, 1.9))
    _cam(ctx, 3721, 4080, (340, 13.5, 4.6), (340, 9.8, 3.8), (340, -0.3, 2.2))
    _cam(ctx, 4081, 4530, (382, 13.5, 4.6), (381, 10.2, 3.9), (380, 0, 2.8))

    # ================= CHAPTER 5 (x=400): INTERROGATION ROOM =================
    _room(400, "C05S", P5)
    # single hanging lime lamp over the interrogation table
    C.cylinder("C05S_LampCord", (400, -1.5, 4.5), (0, 0, 0), 0.03, 1.5, P5["char"])
    C.cone("C05S_LampShade", (400, -1.5, 3.6), (0, 0, 0), 0.45, 0.5, P5["lime"])
    C.point_light("C05S_LampLight", (400, -1.5, 3.2), 260, color=(0.7, 1.0, 0.3))
    C.point_light("C05S_WarmFill", (402.5, 2.5, 2.5), 120, color=(1.0, 0.82, 0.55))
    C.box("C05S_WallPanel", (397.2, -4.8, 2.5), (1.4, 0.03, 2.0), P5["char2"])
    C.rbox("C05S_Rug", (400, 1.8, 0.03), (2.6, 1.6, 0.05), P5["cream_dark"])
    C.rbox("C05S_Table", (400, -1.5, 0.75), (3.0, 1.4, 0.14), P5["char2"])
    for dx, dy in ((-1.4, -0.6), (1.4, -0.6), (-1.4, 0.6), (1.4, 0.6)):
        C.box(f"C05S_TableLeg{dx}{dy}", (400 + dx, -1.5 + dy, 0.35),
              (0.08, 0.08, 0.35), P5["char"])
    C.rbox("C05S_CaseFile", (399.2, -1.5, 0.9), (1.0, 0.7, 0.08), P5["cream"])
    C.box("C05S_FileLabel", (399.2, -1.14, 0.9), (0.5, 0.02, 0.1), P5["lime"])
    # second small file stack on the table + warm light on the right
    _stack("C05S_Files2", 400.6, -1.5, 0.82, 2, P5, file_h=0.12)
    C.point_light("C05S_WarmRight", (403.5, 1.5, 2.0), 100, color=(1.0, 0.82, 0.55))
    # two chairs facing each other across the table (near chair off to the
    # side so it never blocks the nerd)
    C.rbox("C05S_Chair1", (398.0, 0.4, 0.45), (0.9, 0.9, 0.12), P5["char2"])
    C.rbox("C05S_Chair1Back", (398.0, 0.85, 1.0), (0.9, 0.1, 1.1), P5["char2"])
    C.rbox("C05S_Chair2", (400, -3.4, 0.45), (0.9, 0.9, 0.12), P5["char2"])
    C.rbox("C05S_Chair2Back", (400, -3.85, 1.0), (0.9, 0.1, 1.1), P5["char2"])
    # brain in a jar on the side table
    C.cylinder("C05S_JarStand", (402.8, -3.6, 0.7), (0, 0, 0), 0.35, 1.4, P5["char2"])
    C.cylinder("C05S_Jar", (402.8, -3.6, 1.9), (0, 0, 0), 0.55, 0.9, P5["mirror"])
    C.sphere("C05S_JarBrain", (402.8, -3.6, 1.9), (0.4, 0.4, 0.35), P5["lime"], seg=20)

    # --- illu A (x=440): three jobs — vault, mask, eye (interrogation props) ---
    _illus(440, "C05A", P5)
    for i, x in enumerate((436.5, 440.0, 443.5)):
        C.cylinder(f"C05A_Ped{i}", (x, 0, 0.45), (0, 0, 0), 0.7, 0.9, P5["char2"])
    # job 1: hold the truth — cream vault with lime dial (screen-left first)
    C.rbox("C05A_Vault", (443.5, 0, 1.5), (1.3, 1.0, 1.2), P5["cream"])
    _dial = C.torus("C05A_Dial", (443.5, 0.55, 1.5), P5["lime"], major=0.25, minor=0.06)
    _dial.rotation_euler = (math.radians(90), 0, 0)
    C.box("C05A_Keyhole", (443.5, 0.52, 1.15), (0.08, 0.04, 0.18), P5["char"])
    # job 2: build a false story — charcoal mask with lime eyes
    C.sphere("C05A_Mask", (440, 0, 1.7), (0.75, 0.3, 0.55), P5["char2"], seg=24)
    C.sphere("C05A_MaskEyeL", (439.7, 0.28, 1.8), (0.09, 0.09, 0.09), P5["lime"], seg=10)
    C.sphere("C05A_MaskEyeR", (440.3, 0.28, 1.8), (0.09, 0.09, 0.09), P5["lime"], seg=10)
    C.box("C05A_MaskMouth", (440, 0.28, 1.45), (0.3, 0.04, 0.06), P5["lime"])
    # job 3: watch the listener's face — cream eye with lime iris
    C.sphere("C05A_Eye", (436.5, 0, 1.7), (0.65, 0.4, 0.65), P5["cream"], seg=24)
    C.sphere("C05A_Iris", (436.5, 0.35, 1.7), (0.3, 0.15, 0.3), P5["lime"], seg=16)
    C.sphere("C05A_Pupil", (436.5, 0.48, 1.7), (0.14, 0.14, 0.14), P5["char"], seg=12)
    # lime arrows between the three jobs (flow left-to-right on screen)
    for i, x in enumerate((438.25, 441.75)):
        C.cylinder(f"C05A_ArrowShaft{i}", (x, 0, 1.5), (0, math.radians(90), 0),
                   0.07, 0.9, P5["lime"])
        C.cone(f"C05A_ArrowHead{i}", (x - 0.65, 0, 1.5), (0, math.radians(90), 0),
               0.2, 0.45, P5["lime"])

    # --- illu B (x=480): TIMER RACE — words at f5445: "In lab tests, lies
    # also take measurably longer to come out than truths". Two lanes run
    # from the brain (prefrontal, working harder, mounted small on the back
    # wall like a display, NOT a floating orb) to the finish line: the TRUTH
    # runner (cream arrow) is already at the line, the LIE runner (lime
    # arrow) lags halfway; a STOPWATCH (ring + top button + loop) times each
    # lane — truth short hands, lie long lime hand; lie costs a stack of
    # coins, truth costs one ("lying is expensive, honesty is the cheap
    # default").
    _illus(480, "C05B", P5)
    # parent round-4 verdict: the two grey wall panels read as dead space.
    # Fill each with a race/lab equipment rack mounted on the panel face
    # (shelf + beaker + flask + spare stopwatch + test tubes, lime strip on
    # top). No brain image, no text — dressing only, panels become backing.
    for _sfx, _px in (("L", 475.8), ("R", 484.2)):
        C.box(f"C05B_RackStrip{_sfx}", (_px, -2.28, 3.45), (0.7, 0.02, 0.06), P5["lime"])
        C.rbox(f"C05B_RackShelfU{_sfx}", (_px, -2.15, 2.3), (1.2, 0.3, 0.08), P5["cream_dark"])
        C.cylinder(f"C05B_RackBeaker{_sfx}", (_px - 0.35, -2.15, 2.565), (0, 0, 0),
                   0.16, 0.45, P5["cream"])
        C.sphere(f"C05B_RackFlask{_sfx}", (_px, -2.15, 2.52), (0.18, 0.18, 0.18), P5["lime"], seg=16)
        C.cylinder(f"C05B_RackFlaskNeck{_sfx}", (_px, -2.15, 2.70), (0, 0, 0),
                   0.06, 0.2, P5["cream"])
        _sw = C.torus(f"C05B_RackWatch{_sfx}", (_px + 0.35, -2.15, 2.50), P5["cream"],
                      major=0.16, minor=0.04)
        _sw.rotation_euler = (math.radians(90), 0, 0)
        C.cylinder(f"C05B_RackWatchFace{_sfx}", (_px + 0.35, -2.15, 2.50),
                   (math.radians(90), 0, 0), 0.12, 0.03, P5["lime_dim"])
        C.cylinder(f"C05B_RackWatchBtn{_sfx}", (_px + 0.35, -2.15, 2.68), (0, 0, 0),
                   0.03, 0.08, P5["char"])
        C.rbox(f"C05B_RackShelfD{_sfx}", (_px, -2.15, 1.65), (1.2, 0.3, 0.08), P5["cream_dark"])
        C.cylinder(f"C05B_RackTube1{_sfx}", (_px - 0.3, -2.15, 1.89), (0, 0, 0),
                   0.07, 0.4, P5["lime"])
        C.cylinder(f"C05B_RackTube2{_sfx}", (_px + 0.3, -2.15, 1.89), (0, 0, 0),
                   0.07, 0.4, P5["cream"])
        C.cylinder(f"C05B_RackBottle{_sfx}", (_px, -2.15, 1.84), (0, 0, 0),
                   0.1, 0.3, P5["cream"])
    C.rbox("C05B_BrainShelf", (480, -1.9, 2.7), (1.6, 0.4, 0.25), P5["char2"])
    _brain = C.sphere("C05B_Brain", (480, -1.7, 3.5), (0.85, 0.6, 0.65), P5["cream"], seg=32)
    for p in _brain.data.polygons:
        p.use_smooth = True
    C.sphere("C05B_Prefrontal", (480, -1.05, 3.55), (0.45, 0.28, 0.4), P5["lime"], seg=20)
    for i, (x, z) in enumerate(((479.4, 3.95), (480.4, 4.05), (479.8, 3.55))):
        C.sphere(f"C05B_Vessel{i}", (x, -1.05, z), (0.08, 0.08, 0.08), P5["lime_dim"], seg=10)
    # the two lanes: truth = cream (fast, clean), lie = charcoal (slow)
    C.rbox("C05B_LaneT", (477.5, 0.5, 0.03), (0.9, 4.0, 0.06), P5["cream_dark"])
    C.rbox("C05B_LaneL", (482.5, 0.5, 0.03), (0.9, 4.0, 0.06), P5["char2"])
    C.box("C05B_EdgeL", (476.9, 0.5, 0.05), (0.03, 2.0, 0.03), P5["lime"])
    C.box("C05B_EdgeR", (483.1, 0.5, 0.05), (0.03, 2.0, 0.03), P5["lime"])
    C.box("C05B_StartLine", (480, -1.4, 0.05), (3.4, 0.15, 0.06), P5["cream"])
    C.box("C05B_FinishLine", (480, 2.2, 0.05), (3.4, 0.15, 0.06), P5["lime"])
    C.point_light("C05B_Warm2", (480, 3.5, 2.5), 150, color=(1.0, 0.82, 0.55))
    # truth runner already at the finish; lie runner lags halfway
    _ta = C.cone("C05B_TruthArrow", (477.5, 1.9, 0.35), (math.radians(-90), 0, 0),
                 0.3, 0.7, P5["cream"])
    C.cylinder("C05B_TruthShaft", (477.5, 1.15, 0.35), (math.radians(90), 0, 0),
               0.08, 0.8, P5["cream"])
    _la = C.cone("C05B_LieArrow", (482.5, -0.6, 0.35), (math.radians(-90), 0, 0),
                 0.3, 0.7, P5["lime"])
    C.cylinder("C05B_LieShaft", (482.5, -1.35, 0.35), (math.radians(90), 0, 0),
               0.08, 0.8, P5["lime"])
    # finish STOPWATCHES at the end of each lane (ring + top button + loop),
    # not plain clock dials. truth = cream face, short hands (fast);
    # lie = charcoal face, long lime hand (slow)
    for tag, x, lie_clock in (("C05B_ClockT", 477.5, False), ("C05B_ClockL", 482.5, True)):
        _ring = C.torus(f"{tag}_Ring", (x, 2.9, 1.9), P5["cream"], major=0.65, minor=0.08)
        _ring.rotation_euler = (math.radians(90), 0, 0)
        C.cylinder(f"{tag}_Face", (x, 2.9, 1.9), (math.radians(90), 0, 0),
                   0.6, 0.06, P5["cream"] if not lie_clock else P5["char2"])
        C.cylinder(f"{tag}_Button", (x, 2.9, 2.65), (0, 0, 0), 0.08, 0.15, P5["char"])
        _loop = C.torus(f"{tag}_Loop", (x, 2.9, 2.82), P5["cream"], major=0.12, minor=0.03)
        _loop.rotation_euler = (math.radians(90), 0, 0)
        C.box(f"{tag}_HandH", (x, 2.95, 2.12), (0.05, 0.03, 0.15), P5["char"])
        _mh = C.box(f"{tag}_HandM", (x + (0.12 if lie_clock else 0.08), 2.95, 1.9),
                    (0.05, 0.03, 0.3 if lie_clock else 0.2),
                    P5["lime"] if lie_clock else P5["char"])
        _mh.rotation_euler = (0, math.radians(-50 if lie_clock else -30), 0)
        C.cylinder(f"{tag}_Ped", (x, 2.9, 0.6), (0, 0, 0), 0.12, 1.2, P5["char2"])
    # lying is expensive (stack of 5 lime coins), honesty is cheap (one coin)
    C.cylinder("C05B_CoinT", (476.3, 2.9, 0.15), (0, 0, 0), 0.25, 0.08, P5["cream"])
    for i in range(5):
        C.cylinder(f"C05B_CoinL{i}", (483.7, 2.9, 0.15 + i * 0.08), (0, 0, 0),
                   0.25, 0.08, P5["lime"])

    nerd5 = C.make_nerd("C05A", (400, 0.3, 0))
    ctx.park(nerd5, 1, 400)
    ctx.park(nerd5, 4530, 400)
    ctx.standing(nerd5, 4531, 400, 0.3)
    ctx.standing(nerd5, 4860, 400, 0.3)
    ctx.park(nerd5, 4861, 400)
    ctx.lip(nerd5, 4531, 4860)
    C.key(nerd5["head"], "rotation_euler", 4531, (math.radians(-8), 0, 0))
    C.key(nerd5["head"], "rotation_euler", 4860, (math.radians(-8), 0, 0))

    _cam(ctx, 4531, 4860, (403.7, 10.0, 3.6), (402.8, 7.4, 3.2), (399.5, -1.0, 1.7))
    _cam(ctx, 4861, 5220, (440, 13.5, 4.4), (440, 9.6, 3.7), (440, 0, 2.0))
    _cam(ctx, 5221, 5670, (478.5, 16.0, 5.5), (479.5, 12.0, 4.8), (480, 0, 2.2))
