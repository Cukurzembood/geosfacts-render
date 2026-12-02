# sets_ch06_10.py — long-010 "Why Do We Lie?", chapters 6-10.
# Look KHUSUS video 010 (deliverable.md + RULES-ANTI-TEMPLATE.md, HARGA MATI):
# kantor detektif malam jadi HALL OF MIRRORS (tiap cermin nunjukin versi
# sedikit beda dari scene yang sama); TEATER BONEKA yang talinya kalimat
# bercahaya (lime); TERMOMETER RAKSASA bentuk hidung (ch7 signature).
# Palette: CHARCOAL BLACK + ELECTRIC LIME + WARM CREAM. JANGAN pakai palette
# indigo/amber 051 (M_WALL/M_FLOOR) — semua material via C.mat berprefix chapter.
# Tiap chapter: environment + komposisi + ide visual BEDA dari chapter lain.
# Hard cuts, push-in per shot, lens 40, kamera memandang -Y (screen-right = -X).
# Tanpa subtitle, tanpa musik (SFX di post). Pop-up "!": ch7 (Pinocchio
# backwards) dan ch10 (54/100), material lime.
# X-band: chapter N di X0=(N-1)*100; stage di X0, ilustrasi A di X0+40,
# ilustrasi B di X0+80. Semua nama objek berprefix C{NN}_.
import common as C
import bpy
import math

SHOTS = [
    (5671, 6070, "ch6 office stage: hall of mirrors, wired differently"),
    (6071, 6470, "ch6 illu A: two mirrors, control vs liar wiring"),
    (6471, 6870, "ch6 illu B: 12 figures lost in one giant mirror"),
    (6871, 7250, "ch7 office stage: phone lie + thermal camera"),
    (7251, 7630, "ch7 illu A: GIANT nose thermometer + warm forehead"),
    (7631, 8010, "ch7 illu B: 10 thermal faces, 8 flagged + Pinocchio !"),
    (8011, 8480, "ch8 stage: puppet theatre corner in the office"),
    (8481, 8950, "ch8 illu A: puppet, 4 live strings + 2 cut strings"),
    (8951, 9420, "ch8 illu B: straight puppet vs tangled puppet"),
    (9421, 9820, "ch9 stage: evidence board, lime string web"),
    (9821, 10220, "ch9 illu A: word-count jars"),
    (10221, 10620, "ch9 illu B: gauge + 3 verdict cards, wrong 1 in 3"),
    (10621, 10900, "ch10 stage: jury rows, 24,483 judges"),
    (10901, 11500, "ch10 illu A: 100 mirror tiles, 54 lime + !"),
    (11501, 12030, "ch10 stage payoff: open door, truth default"),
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
    raises one arm (mirror-pose variant), 0 = arms down."""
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


def _office(X0, pfx, char, cream, lime):
    """Detective office at night: charcoal floor/walls, cream trim, lime accents."""
    C.box(f"{pfx}_Floor", (X0, 0, -0.1), (8, 6, 0.1), char)
    C.box(f"{pfx}_Wall", (X0, -5, 3.0), (8, 0.15, 3.0), char)
    C.box(f"{pfx}_WallL", (X0 - 7.5, 0, 3.0), (0.15, 6, 3.0), char)
    C.box(f"{pfx}_Trim", (X0, -4.9, 5.9), (8, 0.1, 0.1), cream)
    C.box(f"{pfx}_BaseStrip", (X0, -4.9, 0.25), (8, 0.08, 0.08), lime)
    C.rbox(f"{pfx}_Rug", (X0, 1.2, 0.03), (4.5, 2.6, 0.06), cream, bevel=0.03)
    C.point_light(f"{pfx}_Fill", (X0, 3.0, 5.0), 220, color=(1.0, 0.9, 0.7))


def _dark_back(X0, pfx, char, lime):
    """Illustration void-killer: tall charcoal backdrop + floor + bright fill
    + lime accent strip so the set never reads as black void."""
    C.box(f"{pfx}_Back", (X0, -2.5, 3.5), (9, 0.15, 7.0), char)
    C.box(f"{pfx}_Floor", (X0, 0, -0.1), (10, 6, 0.1), char)
    C.box(f"{pfx}_AccentStrip", (X0, -2.4, 6.6), (9, 0.08, 0.08), lime)
    C.box(f"{pfx}_FloorStrip", (X0, 1.5, 0.05), (9, 0.08, 0.05), lime)
    C.point_light(f"{pfx}_Fill", (X0, 4.0, 5.0), 300, color=(1.0, 0.9, 0.75))
    C.point_light(f"{pfx}_Fill2", (X0, 0, 6.0), 150, color=(1.0, 0.9, 0.7))


def build(ctx):
    # ---- palette 010: charcoal + electric lime + warm cream (per chapter) ----
    C06_CHAR = C.mat("C06_Charcoal", (0.07, 0.07, 0.09), 0.9)
    C06_LIME = C.mat("C06_Lime", (0.62, 1.0, 0.12), 0.5, emit=(0.55, 0.95, 0.1), emit_strength=0.9)
    C06_CREAM = C.mat("C06_Cream", (0.95, 0.90, 0.78), 0.85)
    C06_MIRROR = C.mat("C06_Mirror", (0.72, 0.76, 0.78), 0.25)
    C07_CHAR = C.mat("C07_Charcoal", (0.07, 0.07, 0.09), 0.9)
    C07_LIME = C.mat("C07_Lime", (0.62, 1.0, 0.12), 0.5, emit=(0.55, 0.95, 0.1), emit_strength=0.9)
    C07_CREAM = C.mat("C07_Cream", (0.95, 0.90, 0.78), 0.85)
    C07_COLD = C.mat("C07_Cold", (0.25, 0.60, 1.0), 0.5, emit=(0.2, 0.5, 1.0), emit_strength=0.9)
    C07_WARM = C.mat("C07_Warm", (1.0, 0.30, 0.12), 0.5, emit=(1.0, 0.25, 0.1), emit_strength=0.9)
    C08_CHAR = C.mat("C08_Charcoal", (0.07, 0.07, 0.09), 0.9)
    C08_LIME = C.mat("C08_Lime", (0.62, 1.0, 0.12), 0.5, emit=(0.55, 0.95, 0.1), emit_strength=0.9)
    C08_CREAM = C.mat("C08_Cream", (0.95, 0.90, 0.78), 0.85)
    C09_CHAR = C.mat("C09_Charcoal", (0.07, 0.07, 0.09), 0.9)
    C09_LIME = C.mat("C09_Lime", (0.62, 1.0, 0.12), 0.5, emit=(0.55, 0.95, 0.1), emit_strength=0.9)
    C09_CREAM = C.mat("C09_Cream", (0.95, 0.90, 0.78), 0.85)
    C10_CHAR = C.mat("C10_Charcoal", (0.07, 0.07, 0.09), 0.9)
    C10_LIME = C.mat("C10_Lime", (0.62, 1.0, 0.12), 0.5, emit=(0.55, 0.95, 0.1), emit_strength=0.9)
    C10_CREAM = C.mat("C10_Cream", (0.95, 0.90, 0.78), 0.85)
    C10_GLOW = C.mat("C10_Glow", (1.0, 0.93, 0.75), 0.6, emit=(1.0, 0.88, 0.6), emit_strength=1.6)

    # ================= CHAPTER 6 (x=500): HALL OF MIRRORS =================
    X6 = 500
    _office(X6, "C06", C06_CHAR, C06_CREAM, C06_LIME)
    # detective desk: charcoal top, lime lamp, case files
    C.rbox("C06_Desk", (X6 + 3.6, -2.6, 0.75), (1.8, 1.0, 0.12), C06_CHAR, bevel=0.04)
    C.box("C06_DeskLeg", (X6 + 3.6, -2.6, 0.35), (0.1, 0.1, 0.35), C06_CHAR)
    C.cylinder("C06_LampBase", (X6 + 3.6, -2.6, 1.0), (0, 0, 0), 0.14, 0.5, C06_CHAR)
    C.cone("C06_LampShade", (X6 + 3.6, -2.6, 1.4), (0, 0, 0), 0.32, 0.4, C06_LIME)
    C.point_light("C06_LampLight", (X6 + 3.6, -2.0, 1.8), 120, color=(0.75, 1.0, 0.35))
    for i in range(3):
        C.box(f"C06_File{i}", (X6 + 3.2 + i * 0.15, -2.6, 0.9 + i * 0.1),
              (0.55, 0.4, 0.05), C06_CREAM)
    # THREE MIRRORS on the back wall: same scene, slightly different poses.
    # Each mirror carries explicit content ON the glass (lime wiring motif),
    # never a blank grey panel.
    for j, mx in enumerate((X6 - 3.2, X6, X6 + 3.2)):
        C.box(f"C06_MirrorFrame{j}", (mx, -4.85, 3.0), (0.55, 0.08, 1.4), C06_CREAM)
        C.box(f"C06_Mirror{j}", (mx, -4.78, 3.0), (0.45, 0.05, 1.3), C06_MIRROR)
        C.sphere(f"C06_MirrorBrain{j}", (mx, -4.72, 3.1), (0.22, 0.08, 0.2), C06_CREAM, seg=16)
        for k, dz in enumerate((-0.25, 0.05, 0.3)):
            C.cylinder(f"C06_MirrorWire{j}_{k}", (mx, -4.70, 3.1 + dz),
                       (math.radians(90), 0, 0), 0.03, 0.5, C06_LIME)
    _mini("C06M0", 0, X6 - 3.2, -4.5, 0, 1.15, C06_LIME, arm=0)
    _mini("C06M1", 1, X6, -4.5, 0, 1.15, C06_LIME, arm=1)
    _mini("C06M2", 2, X6 + 3.2, -4.5, 0, 1.15, C06_LIME, arm=-1)
    nerd6 = C.make_nerd("C06A", (X6, 0.3, 0))
    ctx.park(nerd6, 1, X6)
    ctx.park(nerd6, 5670, X6)
    ctx.standing(nerd6, 5671, X6, 0.3, 0)
    ctx.standing(nerd6, 6070, X6, 0.3, 0)
    ctx.park(nerd6, 6071, X6)
    ctx.lip(nerd6, 5671, 6070)
    C.key(nerd6["head"], "rotation_euler", 5671, (math.radians(-8), 0, 0))
    C.key(nerd6["head"], "rotation_euler", 6070, (math.radians(-8), 0, 0))
    _cam(ctx, 5671, 6070, (X6 + 3.4, 11.0, 5.4), (X6 + 2.8, 8.8, 4.8), (X6, -0.3, 1.8))

    # --- ch6 illu A (x=540): TWO MIRRORS, brains wired differently ---
    # Closer together with a lime arrow between them (control -> liar).
    # Brains are two-lobed and smaller; wiring radiates SIDEWAYS in the
    # picture plane so the threads read as threads, not dots.
    _dark_back(540, "C06A", C06_CHAR, C06_LIME)
    for j, mx in enumerate((537.5, 542.5)):
        C.box(f"C06A_MirrorFrame{j}", (mx, -1.6, 3.2), (1.15, 0.12, 2.8), C06_CREAM)
        C.box(f"C06A_Mirror{j}", (mx, -1.5, 3.2), (1.0, 0.06, 2.65), C06_MIRROR)
    C.sphere("C06A_BrainControl", (537.5, -1.1, 4.3), (0.8, 0.55, 0.65), C06_CREAM, seg=24)
    C.sphere("C06A_BrainControlLobe", (537.9, -1.0, 4.6), (0.45, 0.4, 0.4), C06_CREAM, seg=20)
    C.sphere("C06A_BrainLiar", (542.5, -1.1, 4.3), (0.85, 0.6, 0.7), C06_CREAM, seg=24)
    C.sphere("C06A_BrainLiarLobe", (542.9, -1.0, 4.6), (0.5, 0.42, 0.42), C06_CREAM, seg=20)
    for j, dz in enumerate((3.7, 4.1, 4.5)):
        C.cylinder(f"C06A_WireC{j}", (536.4, -0.9, dz), (0, math.radians(90), 0),
                   0.05, 1.6, C06_LIME)
    for j, dz in enumerate((3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0)):
        C.cylinder(f"C06A_WireL{j}", (542.5, -0.9, dz), (0, math.radians(90), 0),
                   0.07, 2.6, C06_LIME)
    # lime arrow in the middle, pointing from control (right) to liar (left)
    C.cylinder("C06A_ArrowShaft", (540, -0.6, 2.2), (0, math.radians(90), 0),
               0.09, 2.2, C06_LIME)
    C.cone("C06A_ArrowHead", (538.7, -0.6, 2.2), (0, math.radians(-90), 0),
           0.3, 0.7, C06_LIME)
    # floor plinths under each mirror
    C.box("C06A_PlinthC", (537.5, -0.5, 0.25), (1.3, 0.8, 0.25), C06_CHAR)
    C.box("C06A_PlinthL", (542.5, -0.5, 0.25), (1.3, 0.8, 0.25), C06_CHAR)
    _cam(ctx, 6071, 6470, (541, 12.5, 2.6), (540.5, 10.5, 2.8), (540, 0, 3.2))

    # --- ch6 illu B (x=580): 12 figures lost inside ONE GIANT MIRROR ---
    _dark_back(580, "C06B", C06_CHAR, C06_LIME)
    C.box("C06B_GiantFrame", (580, -1.2, 3.0), (5.8, 0.12, 3.1), C06_CREAM)
    C.box("C06B_GiantMirror", (580, -1.1, 3.0), (5.6, 0.06, 2.95), C06_MIRROR)
    for i in range(12):
        _mini("C06B", i, 575.5 + i * 0.85, 0.3, 0, 0.55,
              C06_LIME if i == 5 else C06_CREAM)
    ring6 = C.torus("C06B_Ring", (579.75, 1.0, 0.85), C06_LIME, major=0.17, minor=0.032)
    ring6.scale = (3.0, 3.0, 3.0)
    _cam(ctx, 6471, 6870, (580, 14.5, 3.6), (580, 11.5, 3.2), (579, 0, 2.4))

    # ================= CHAPTER 7 (x=600): THERMAL NOSE =================
    X7 = 600
    _office(X7, "C07", C07_CHAR, C07_CREAM, C07_LIME)
    # desk with phone (the lie happens on a call) + thermal camera on tripod
    C.rbox("C07_Desk", (X7 - 3.4, -2.2, 0.8), (1.6, 1.0, 0.12), C07_CHAR, bevel=0.04)
    phone = C.rbox("C07_Phone", (X7 - 3.7, -2.2, 1.0), (0.28, 0.08, 0.55), C07_CHAR, bevel=0.03)
    phone.rotation_euler = (0, 0, math.radians(15))
    for k, (dx, dy) in enumerate(((-0.4, 0), (0.4, 0), (0, -0.4))):
        C.cylinder(f"C07_Tripod{k}", (X7 + 3.4 + dx, -2.0 + dy, 0.7), (math.radians(12), 0, 0),
                   0.05, 1.4, C07_CHAR)
    C.box("C07_ThermalCam", (X7 + 3.4, -2.0, 1.6), (0.35, 0.3, 0.3), C07_CHAR)
    C.cylinder("C07_ThermalLens", (X7 + 3.4, -1.7, 1.6), (math.radians(90), 0, 0),
               0.14, 0.2, C07_COLD)
    # thermal photo pinned on the wall: cream face, blue nose tip, red forehead
    C.box("C07_ThermalPhoto", (X7 + 1.2, -4.85, 3.6), (1.1, 0.06, 0.9), C07_CREAM)
    C.box("C07_PhotoHead", (X7 + 1.2, -4.78, 3.6), (0.9, 0.04, 0.7), C07_CREAM)
    C.box("C07_PhotoWarm", (X7 + 1.2, -4.74, 3.85), (0.9, 0.03, 0.25), C07_WARM)
    C.sphere("C07_PhotoCold", (X7 + 1.2, -4.72, 3.35), (0.14, 0.08, 0.14), C07_COLD, seg=12)
    nerd7 = C.make_nerd("C07A", (X7, 0.3, 0))
    ctx.park(nerd7, 1, X7)
    ctx.park(nerd7, 6870, X7)
    ctx.standing(nerd7, 6871, X7, 0.3, 0)
    ctx.standing(nerd7, 7250, X7, 0.3, 0)
    ctx.park(nerd7, 7251, X7)
    ctx.lip(nerd7, 6871, 7250)
    C.key(nerd7["head"], "rotation_euler", 6871, (math.radians(-8), 0, 0))
    C.key(nerd7["head"], "rotation_euler", 7250, (math.radians(-8), 0, 0))
    _cam(ctx, 6871, 7250, (X7 + 3.4, 11.0, 5.4), (X7 + 2.8, 8.8, 4.8), (X7, -0.3, 1.8))

    # --- ch7 illu A (x=640): SIGNATURE — giant nose thermometer ---
    # Giant head (cream) in profile; nose points screen-right (-X); the nose
    # IS the thermometer: red fill near the face cooling to BLUE at the tip,
    # while the forehead patch glows WARM red (blue->red).
    _dark_back(640, "C07A", C07_CHAR, C07_LIME)
    head = C.sphere("C07A_GiantHead", (642.5, -1.5, 3.4), (2.2, 1.6, 2.6), C07_CREAM, seg=32)
    for p in head.data.polygons:
        p.use_smooth = True
    C.sphere("C07A_ForeheadWarm", (641.0, -0.5, 5.3), (1.4, 0.85, 0.95), C07_WARM, seg=20)
    nose = C.cone("C07A_GiantNose", (639.0, -0.5, 3.6), (0, math.radians(-90), 0),
                  1.3, 4.0, C07_CREAM)
    for p in nose.data.polygons:
        p.use_smooth = True
    C.sphere("C07A_NoseTipCold", (636.8, -0.5, 3.6), (0.8, 0.8, 0.8), C07_COLD, seg=20)
    # thermometer fill, NO opaque glass tube (3 Des QC round 7: glass cream
    # menyembunyikan isi merah->biru, tabung render abu polos). Fill merah
    # (dekat wajah) -> biru (ujung hidung) langsung terlihat + bulb dingin.
    C.cylinder("C07A_ThermoRed", (639.6, 0.4, 4.7), (0, math.radians(90), 0),
               0.17, 2.4, C07_WARM)
    C.cylinder("C07A_ThermoBlue", (637.4, 0.4, 4.7), (0, math.radians(90), 0),
               0.17, 2.4, C07_COLD)
    C.sphere("C07A_ThermoBulb", (636.0, 0.4, 4.7), (0.35, 0.35, 0.35), C07_COLD, seg=16)
    # kamera ditarik mundur + target di tengah susunan (3 Des QC round 7:
    # kepala ke-crop kiri, jarak lama setengah lebar pandang cuma ~4.5 unit
    # padahal susunan selebar 9 unit). Jarak ~16-17 -> setengah lebar ~6.
    _cam(ctx, 7251, 7630, (640.2, 17.0, 4.0), (640.2, 15.0, 3.8), (640.2, -0.5, 3.5))

    # --- ch7 illu B (x=680): 10 thermal faces, 8 flagged (blue nose) ---
    _dark_back(680, "C07B", C07_CHAR, C07_LIME)
    for i in range(10):
        x = 676.0 + i * 0.9
        C.sphere(f"C07B_Head{i}", (x, 0.5, 1.6), (0.5, 0.4, 0.5), C07_CREAM, seg=20)
        C.cone(f"C07B_Nose{i}", (x, 0.95, 1.6), (math.radians(90), 0, 0),
               0.18, 0.5, C07_CREAM)
        tip = C07_COLD if i < 8 else C07_CREAM
        C.sphere(f"C07B_Tip{i}", (x, 1.2, 1.6), (0.16, 0.16, 0.16), tip, seg=12)
        if i < 8:
            C.box(f"C07B_Warm{i}", (x, 0.5, 2.05), (0.5, 0.06, 0.15), C07_WARM)
    bang7_f = ctx.word_frame("backwards", 7977)
    _popup(ctx, "C07B_Bang", "!", (682.5, 0.5, 5.0), bang7_f, 8010, C07_LIME)
    _cam(ctx, 7631, 8010, (680, 12.5, 3.4), (680, 10.5, 3.1), (680, 0, 2.6))

    # ================= CHAPTER 8 (x=700): PUPPET THEATRE =================
    X8 = 700
    _office(X8, "C08", C08_CHAR, C08_CREAM, C08_LIME)
    # puppet theatre corner: posts + lime-trimmed beam + one puppet on strings
    for sx in (-1, 1):
        C.box(f"C08_Post{'L' if sx < 0 else 'R'}", (X8 + sx * 2.2, -4.6, 2.5),
              (0.12, 0.12, 2.5), C08_CHAR)
    C.box("C08_Beam", (X8, -4.6, 5.0), (2.4, 0.12, 0.12), C08_LIME)
    _mini("C08P", 0, X8, -4.2, 0, 0.9, C08_CREAM)
    C.cylinder("C08_StringL", (X8 - 0.25, -4.2, 3.6), (0, 0, 0), 0.03, 1.8, C08_LIME)
    C.cylinder("C08_StringR", (X8 + 0.25, -4.2, 3.6), (0, 0, 0), 0.03, 1.8, C08_LIME)
    nerd8 = C.make_nerd("C08A", (X8, 0.3, 0))
    ctx.park(nerd8, 1, X8)
    ctx.park(nerd8, 8010, X8)
    ctx.standing(nerd8, 8011, X8, 0.3, 0)
    ctx.standing(nerd8, 8480, X8, 0.3, 0)
    ctx.park(nerd8, 8481, X8)
    ctx.lip(nerd8, 8011, 8480)
    C.key(nerd8["head"], "rotation_euler", 8011, (math.radians(-8), 0, 0))
    C.key(nerd8["head"], "rotation_euler", 8480, (math.radians(-8), 0, 0))
    _cam(ctx, 8011, 8480, (X8 + 3.4, 11.0, 5.4), (X8 + 2.8, 8.8, 4.8), (X8, -0.3, 1.8))

    # --- ch8 illu A (x=740): puppet, 4 LIVE lime strings + 2 CUT strings ---
    _dark_back(740, "C08A", C08_CHAR, C08_LIME)
    for sx in (-1, 1):
        C.box(f"C08A_Post{'L' if sx < 0 else 'R'}", (740 + sx * 3.4, -1.5, 2.8),
              (0.15, 0.15, 2.8), C08_CHAR)
    C.box("C08A_Beam", (740, -1.5, 5.6), (3.55, 0.15, 0.15), C08_LIME)
    _mini("C08A", 0, 737.0, 0, 0, 1.1, C08_CREAM)
    # 4 live strings: head, mouth, chest, hand — taut lime, glowing
    for k, (sx, sz) in enumerate(((-0.2, 2.1), (0.2, 2.1), (-0.35, 1.2), (0.35, 1.2))):
        C.cylinder(f"C08A_Live{k}", (737.0 + sx, 0, (5.6 + sz) / 2), (0, 0, 0), 0.055,
                   5.6 - sz, C08_LIME)
    # 2 cut strings: dulu tergeletak di lantai warna charcoal -> TIDAK KELIHATAN
    # (QC round 7: 70% void, tali putus tidak terbaca). Sekarang menggantung
    # dari balok, cream terang, miring + putus di tengah udara, jelas terpotong.
    C.cylinder("C08A_Cut1", (738.4, 0, 4.3), (0, 0, math.radians(28)),
               0.05, 1.8, C08_CREAM)
    C.cylinder("C08A_Cut2", (735.7, 0, 4.1), (0, 0, math.radians(-32)),
               0.05, 1.6, C08_CREAM)
    # the 1338 estimates: a tall stack of case files, lime top sheet
    for i in range(12):
        C.box(f"C08A_File{i}", (744.5, 0.5, 0.12 + i * 0.14),
              (0.9, 0.6, 0.06), C08_CREAM if i % 3 else C08_CHAR)
    C.box("C08A_FileTop", (744.5, 0.5, 1.85), (0.9, 0.6, 0.06), C08_LIME)
    # kamera dipusatkan ke boneka + didekatkan (QC round 7: boneka kecil di
    # tepi kanan karena kamera membingkai boneka + tumpukan file sekaligus).
    _cam(ctx, 8481, 8950, (737, 11.5, 3.2), (737, 9.5, 3.0), (737, 0, 2.3))

    # --- ch8 illu B (x=780): straight puppet (ringed) vs tangled puppet ---
    _dark_back(780, "C08B", C08_CHAR, C08_LIME)
    # left: perfectly straight puppet, taut strings, lime ring = suspicious
    _mini("C08B", 0, 776.5, 0, 0, 1.1, C08_CREAM)
    for k, sx in enumerate((-0.25, 0.25)):
        C.cylinder(f"C08B_Taut{k}", (776.5 + sx, 0, 4.0), (0, 0, 0), 0.035, 3.6, C08_LIME)
    ring8b = C.torus("C08B_Ring", (776.5, 0.8, 1.6), C08_LIME, major=0.17, minor=0.032)
    ring8b.scale = (5.0, 5.0, 5.0)
    # right: tangled puppet, tilted, wavy knotted strings overhead
    _mini("C08B", 1, 783.5, 0, 0, 1.1, C08_CHAR)
    for i in range(9):
        x = 782.2 + i * 0.32
        z = 4.6 + 0.3 * math.sin(i * 1.4)
        C.sphere(f"C08B_Knot{i}", (x, 0, z), (0.12, 0.12, 0.12), C08_LIME, seg=10)
    C.cylinder("C08B_Tangle1", (783.5, 0, 3.4), (0, 0, math.radians(25)), 0.035, 2.2, C08_LIME)
    C.cylinder("C08B_Tangle2", (783.5, 0, 3.4), (0, 0, math.radians(-30)), 0.035, 2.0, C08_LIME)
    _cam(ctx, 8951, 9420, (780, 13.0, 3.2), (780, 10.8, 3.0), (780, 0, 2.6))

    # ================= CHAPTER 9 (x=800): EVIDENCE BOARD =================
    X9 = 800
    _office(X9, "C09", C09_CHAR, C09_CREAM, C09_LIME)
    # evidence board: cream board, dark cards, lime string web (thin boxes
    # rotated in the board plane)
    C.box("C09_Board", (X9, -4.85, 3.2), (2.8, 0.08, 1.8), C09_CREAM)
    cards = [(X9 - 1.8, 4.2), (X9 - 0.6, 3.4), (X9 + 0.8, 4.3),
             (X9 + 1.9, 3.3), (X9 - 1.4, 2.4), (X9 + 1.2, 2.3)]
    for i, (cx, cz) in enumerate(cards):
        C.box(f"C09_Card{i}", (cx, -4.76, cz), (0.45, 0.04, 0.6), C09_CHAR)
    links = [(0, 1), (1, 2), (2, 3), (1, 4), (2, 5), (4, 5)]
    for k, (a, b) in enumerate(links):
        ax, az = cards[a]
        bx, bz = cards[b]
        dx, dz = bx - ax, bz - az
        ln = math.hypot(dx, dz)
        s = C.box(f"C09_String{k}", ((ax + bx) / 2, -4.72, (az + bz) / 2),
                  (ln / 2, 0.02, 0.02), C09_LIME)
        s.rotation_euler = (0, -math.atan2(dz, dx), 0)
    nerd9 = C.make_nerd("C09A", (X9, 0.3, 0))
    ctx.park(nerd9, 1, X9)
    ctx.park(nerd9, 9420, X9)
    ctx.standing(nerd9, 9421, X9, 0.3, 0)
    ctx.standing(nerd9, 9820, X9, 0.3, 0)
    ctx.park(nerd9, 9821, X9)
    ctx.lip(nerd9, 9421, 9820)
    C.key(nerd9["head"], "rotation_euler", 9421, (math.radians(-8), 0, 0))
    C.key(nerd9["head"], "rotation_euler", 9820, (math.radians(-8), 0, 0))
    _cam(ctx, 9421, 9820, (X9 + 3.4, 11.0, 5.4), (X9 + 2.8, 8.8, 4.8), (X9, -0.3, 1.8))

    # --- ch9 illu A (x=840): WORD-COUNT JARS ---
    # QC round 7: stoples dinding penuh (2.2) + tutup = isi KETUTUP, frame
    # cuma 3 silinder abu. Sekarang stoples TERBUKA (dinding 1.4, tanpa tutup)
    # dan isi menumpuk DI ATAS bibir + label teks, jadi level isi terbaca.
    _dark_back(840, "C09A", C09_CHAR, C09_LIME)
    # jar 1 (I/me): nearly empty, 2 cream cubes on the rim
    # jar 2 (negative emotion): full, lime cubes piled above the rim
    # jar 3 (simpler sentences): 3 tall cream bars
    for jx in (836, 840, 844):
        C.cylinder(f"C09A_Jar{jx}", (jx, 0, 0.7), (0, 0, 0), 0.9, 1.4, C09_CREAM)
    for i in range(2):
        C.box(f"C09A_Self{i}", (835.6 + i * 0.7, 0, 1.55), (0.3, 0.3, 0.3), C09_CREAM)
    for row in range(4):
        for col in range(3):
            C.box(f"C09A_Neg{row}_{col}", (839.4 + col * 0.6, 0, 0.45 + row * 0.6),
                  (0.28, 0.28, 0.28), C09_LIME)
    for i, h in enumerate((2.0, 1.8, 2.1)):
        C.box(f"C09A_Short{i}", (843.4 + i * 0.6, 0, h / 2), (0.25, 0.25, h / 2), C09_CREAM)
    _popup(ctx, "C09A_LblSelf", "I / ME", (836, 0, 3.3), 9821, 10220, C09_LIME, size=0.7)
    _popup(ctx, "C09A_LblNeg", "NEGATIVE", (840, 0, 3.6), 9821, 10220, C09_LIME, size=0.55)
    _popup(ctx, "C09A_LblShort", "SIMPLE", (844, 0, 3.3), 9821, 10220, C09_LIME, size=0.65)
    # kamera ditarik mundur (QC round 7: tepi stoples nyaris ke-crop).
    _cam(ctx, 9821, 10220, (840, 15.5, 3.5), (840, 13.5, 3.3), (840, 0, 2.0))

    # --- ch9 illu B (x=880): the sorting computer + 2 story stacks + verdicts ---
    # The program counts word types and SORTS stories: a charcoal computer with
    # a lime screen, two stacks of sorted story cards (67 right / 61 right is
    # told by the stacks + the verdict cards: 2 lime RIGHT, 1 charcoal WRONG).
    _dark_back(880, "C09B", C09_CHAR, C09_LIME)
    C.box("C09B_Computer", (877, -0.8, 1.4), (1.1, 0.8, 1.4), C09_CHAR)
    C.box("C09B_Screen", (877, 0.05, 1.9), (1.5, 0.06, 1.0), C09_LIME)
    C.box("C09B_Keyboard", (877, 0.3, 0.15), (1.2, 0.5, 0.08), C09_CHAR)
    for i in range(8):
        C.box(f"C09B_StackA{i}", (881.5, 0.5, 0.12 + i * 0.13),
              (0.9, 0.6, 0.06), C09_CREAM if i % 2 else C09_LIME)
    for i in range(7):
        C.box(f"C09B_StackB{i}", (884.5, 0.5, 0.12 + i * 0.13),
              (0.9, 0.6, 0.06), C09_CREAM if i % 2 else C09_CHAR)
    for i, m in enumerate((C09_LIME, C09_LIME, C09_CHAR)):
        C.rbox(f"C09B_Verdict{i}", (881.5 + i * 1.4, 1.6, 0.8), (1.1, 0.1, 1.6), m, bevel=0.05)
    # QC round 7: layar lime KOSONG + kartu vonis tanpa isi -> "salah 1 dari 3"
    # tidak terbaca. Angka + label teks sekarang ditempel di depan set.
    _popup(ctx, "C09B_Pct", "61%", (877, 0.4, 1.9), 10221, 10620, C09_CHAR, size=0.7)
    # QC round 9: label "WRONG"+"RIGHT" bertumpuk (teks CENTER, size 0.55
    # ~1.65 lebar > jarak anchor 1.4) -> kecilin + renggangin anchor.
    _popup(ctx, "C09B_LblR1", "RIGHT", (881.3, 1.6, 2.05), 10221, 10620, C09_LIME, size=0.42)
    _popup(ctx, "C09B_LblR2", "RIGHT", (882.9, 1.6, 2.05), 10221, 10620, C09_LIME, size=0.42)
    _popup(ctx, "C09B_LblW", "WRONG", (884.5, 1.6, 2.05), 10221, 10620, C09_CREAM, size=0.42)
    # kamera dipusat ke tengah set + ditarik mundur (QC round 7: tumpukan
    # kartu di tepi kiri ke-crop, layar di kanan mepet).
    _cam(ctx, 10221, 10620, (881, 15.0, 3.8), (881, 13.0, 3.5), (881, 0, 2.2))

    # ================= CHAPTER 10 (x=900): JURY + MIRROR TILES + DOOR =================
    X10 = 900
    _office(X10, "C10", C10_CHAR, C10_CREAM, C10_LIME)
    # jury rows: 24 mini figures facing the camera behind the nerd
    n = 0
    for row, ry in enumerate((-1.5, -2.5, -3.5)):
        for col in range(8):
            _mini("C10J", n, 896.5 + col * 1.0, ry, 0, 0.8,
                  C10_CREAM if (row + col) % 3 else C10_LIME)
            n += 1
    nerd10 = C.make_nerd("C10A", (X10, 1.5, 0))
    ctx.park(nerd10, 1, X10)
    ctx.park(nerd10, 10620, X10)
    ctx.standing(nerd10, 10621, X10, 1.5, 0)
    ctx.standing(nerd10, 10900, X10, 1.5, 0)
    ctx.park(nerd10, 10901, X10)
    ctx.standing(nerd10, 11501, 980, 1.5, 0)
    ctx.standing(nerd10, 12030, 980, 1.5, 0)
    ctx.park(nerd10, 12031, X10)
    ctx.lip(nerd10, 10621, 10900)
    ctx.lip(nerd10, 11501, 12030)
    C.key(nerd10["head"], "rotation_euler", 10621, (math.radians(-8), 0, 0))
    C.key(nerd10["head"], "rotation_euler", 10900, (math.radians(-8), 0, 0))
    C.key(nerd10["head"], "rotation_euler", 11501, (math.radians(-8), 0, 0))
    C.key(nerd10["head"], "rotation_euler", 12030, (math.radians(-8), 0, 0))
    _cam(ctx, 10621, 10900, (X10 + 3.4, 11.0, 5.4), (X10 + 2.8, 8.8, 4.8), (X10, -0.3, 1.8))

    # --- ch10 illu A (x=940): 100 MIRROR TILES, 54 lime / 46 charcoal ---
    _dark_back(940, "C10A", C10_CHAR, C10_LIME)
    for r in range(10):
        for c in range(10):
            idx = r * 10 + c
            m = C10_LIME if idx < 54 else C10_CHAR
            C.rbox(f"C10A_Tile{r}_{c}", (936.2 + c * 0.85, -0.5, 0.6 + r * 0.5),
                   (0.38, 0.06, 0.22), m, bevel=0.02)
    f54 = ctx.word_frame("54", 10932)
    _popup(ctx, "C10A_Bang", "!", (943, 1.0, 5.3), f54, f54 + 168, C10_LIME)
    _cam(ctx, 10901, 11500, (940, 13.5, 3.2), (940, 11.0, 3.0), (940, 0, 2.8))

    # --- ch10 stage payoff (x=980): OPEN DOOR, truth default ---
    _office(980, "C10B", C10_CHAR, C10_CREAM, C10_LIME)
    C.box("C10B_DoorFrame", (983, -4.85, 2.8), (1.4, 0.12, 2.8), C10_CREAM)
    C.box("C10B_Glow", (983, -4.8, 2.8), (1.1, 0.06, 2.5), C10_GLOW)
    door = C.box("C10B_Door", (984.4, -4.2, 2.4), (0.55, 0.08, 1.25), C10_CHAR)
    door.rotation_euler = (0, math.radians(55), 0)
    C.sphere("C10B_Knob", (984.8, -3.9, 2.4), (0.09, 0.09, 0.09), C10_LIME, seg=10)
    C.sphere("C10B_Bell", (983, -4.6, 5.9), (0.35, 0.35, 0.35), C10_LIME, seg=16)
    C.point_light("C10B_DoorLight", (983, -3.0, 3.0), 150, color=(1.0, 0.9, 0.7))
    _cam(ctx, 11501, 12030, (980 + 3.4, 11.0, 5.4), (980 + 2.8, 8.8, 4.8), (980.5, -0.3, 1.8))
