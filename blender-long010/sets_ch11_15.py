# sets_ch11_15.py — long-010 "Why Do We Lie?" chapters 11-15.
# ANTI-TEMPLATE REDESIGN (Shanty 2 Des 20:36 WIB, HARGA MATI): this video's
# own look ONLY — detective office at night turned into a HALL OF MIRRORS
# (every mirror shows a slightly different version of the same scene), a
# PUPPET THEATER whose strings are glowing sentences, a giant nose
# thermometer cooling red->blue. Palette CHARCOAL BLACK + ELECTRIC LIME +
# WARM CREAM — NO 051 indigo/amber (M_WALL/M_FLOOR never used), no bedroom /
# bookshelf / picture-frame stage, no generic diagram, no repeated symmetric
# center framing. Every chapter: different environment + composition + idea.
#   ch11: detective office + polygraph on the case desk, mirrors behind.
#   ch12: high-angle case desk, then hall-of-mirrors crowd, then puppet
#         theater dinner (social glue = strings that hold people together).
#   ch13: mirror desk, then a puppet TANGLED in its own glowing strings
#         (memory price), then the backwards puppet stage.
#   ch14: tape-wall of little mirrors, police watching a mirror-screen,
#         recap in the hall of mirrors (mini nose thermometer in one mirror).
#   ch15: office doorway + empty chair in the mirror (the viewer's seat),
#         evidence-tray macro of the tiniest lie, CTA in the mirrors with
#         the nerd off-center (never nerd-center + text).
# 036 structure only: nerd performs, hard cut to illustration of exactly
# what the VO says that second. Hard cuts, camera moving 80%+, lens 40,
# camera looks -Y (screen-right = -X). No subtitles, no music.
# X-band: chapter N at X0=(N-1)*100; stage at X0, illustration A at X0+40,
# illustration B at X0+80. All object names prefixed C{NN}_.
# All state-change keys land ON the camera-cut frame (051 lessons: never key
# two camera states on one frame; never pop 1 frame early).
import math

from mathutils import Vector

import common as C

SHOTS = [
    (12031, 12410, "ch11 stage polygraph hook"),
    (12411, 12790, "ch11 polygraph machine"),
    (12791, 13170, "ch11 fear vs lie needles"),
    (13171, 13570, "ch12 stage spy numbers"),
    (13571, 13970, "ch12 spy test crowd"),
    (13971, 14370, "ch12 social glue dinner"),
    (14371, 14770, "ch13 stage memory price"),
    (14771, 15170, "ch13 memory card stack"),
    (15171, 15570, "ch13 backwards story"),
    (15571, 15970, "ch14 stage backwards interview"),
    (15971, 16370, "ch14 police watch tapes"),
    (16371, 16740, "ch14 recap stage"),
    (16741, 17030, "ch15 stage CTA ask"),
    (17031, 17320, "ch15 smallest lie"),
    (17321, 17604, "ch15 payoff follow"),
]


def _pal(tag):
    """This video's palette, chapter-prefixed (never 051 M_WALL/M_FLOOR)."""
    return {
        "char": C.mat(f"C{tag}_Charcoal", (0.07, 0.07, 0.09), 0.9),
        "char2": C.mat(f"C{tag}_Charcoal2", (0.14, 0.14, 0.16), 0.85),
        "lime": C.mat(f"C{tag}_Lime", (0.62, 0.92, 0.12), 0.5,
                      emit=(0.55, 0.85, 0.10), emit_strength=0.9),
        "lime_soft": C.mat(f"C{tag}_LimeSoft", (0.45, 0.75, 0.15), 0.6),
        "cream": C.mat(f"C{tag}_Cream", (0.93, 0.88, 0.75), 0.85),
        # mirror glass: slightly emissive so a mirror never reads as a
        # dead grey panel (parent QC: mirrors must contain visible content)
        "glass": C.mat(f"C{tag}_MirrorGlass", (0.72, 0.78, 0.82), 0.18,
                       emit=(0.55, 0.60, 0.65), emit_strength=0.25),
    }


def _office(x0, tag, pal):
    """Detective office at night: charcoal floor/walls, lime base trim,
    lime desk lamp. NOT a bedroom: no bed, no bookshelf, no pictures."""
    C.box(f"C{tag}_Floor", (x0, 0, -0.1), (6, 5, 0.1), pal["char2"])
    C.box(f"C{tag}_BackWall", (x0, -3, 3.0), (6, 0.15, 3.0), pal["char"])
    C.box(f"C{tag}_LeftWall", (x0 - 5.9, 0, 3.0), (0.15, 5, 3.0), pal["char"])
    C.box(f"C{tag}_LimeTrim", (x0, -2.85, 0.25), (6, 0.08, 0.12), pal["lime"])
    # practical light strips on the back wall + a low cabinet with files:
    # the office must never read as empty black void (parent QC rule 4)
    for sx in (-1, 1):
        C.box(f"C{tag}_Strip{'L' if sx < 0 else 'R'}", (x0 + sx * 5.2, -2.85, 3.0),
              (0.08, 0.06, 1.4), pal["lime"])
    C.box(f"C{tag}_Cabinet", (x0 - 4.6, -2.2, 0.6), (0.9, 0.6, 0.6), pal["char2"])
    for i in range(3):
        C.box(f"C{tag}_CabFile{i}", (x0 - 4.6, -2.2, 1.3 + i * 0.13),
              (0.6, 0.4, 0.05), pal["cream"] if i % 2 else pal["lime_soft"])
    C.cylinder(f"C{tag}_LampPole", (x0 + 4.2, -2.2, 1.1), (0, 0, 0), 0.07, 2.2, pal["char2"])
    C.cone(f"C{tag}_LampShade", (x0 + 4.2, -2.2, 2.4), (0, 0, 0), 0.45, 0.6, pal["lime"])
    C.point_light(f"C{tag}_OfficeLight", (x0, 3.0, 5.0), 380, color=(1.0, 0.92, 0.75))
    C.point_light(f"C{tag}_CeilFill", (x0, 0, 5.5), 150, color=(1.0, 0.95, 0.85))
    C.point_light(f"C{tag}_LampLight", (x0 + 4.2, -1.8, 2.6), 120, color=(0.75, 1.0, 0.3))


def _illus(xc, tag, pal):
    """Illustration space: charcoal floor + tall back wall + lime trim."""
    C.box(f"C{tag}_Floor", (xc, 0, -0.1), (6, 5, 0.1), pal["char2"])
    C.box(f"C{tag}_BackWall", (xc, -3, 3.5), (6, 0.15, 3.5), pal["char"])
    C.box(f"C{tag}_LimeTrim", (xc, -2.85, 0.25), (6, 0.08, 0.12), pal["lime"])
    for sx in (-1, 1):
        C.box(f"C{tag}_Strip{'L' if sx < 0 else 'R'}", (xc + sx * 5.2, -2.85, 3.4),
              (0.08, 0.06, 1.6), pal["lime"])
    C.point_light(f"C{tag}_Light", (xc, 3.5, 5.5), 420, color=(1.0, 0.92, 0.75))


def _mirror(prefix, x, y, z, w, h, pal, frame="lime"):
    """A mirror: frame + pale glass. Reflections are faked with a small
    figure posed differently just in front of the glass."""
    fm = pal["lime"] if frame == "lime" else pal["char2"]
    C.box(prefix + "_Frame", (x, y, z), (w / 2 + 0.15, 0.08, h / 2 + 0.15), fm)
    C.box(prefix + "_Glass", (x, y + 0.06, z), (w / 2, 0.06, h / 2), pal["glass"])


def _fig(prefix, x, y, z0, body_mat, h=1.0, head_mat=None, cap_mat=None):
    """Simple standing figure: capsule body + round head (+ cap)."""
    body = C.capsule(prefix + "_Body", (x, y, z0 + 0.55 * h), (0, 0, 0),
                     0.26 * h, 0.7 * h, body_mat)
    head = C.sphere(prefix + "_Head", (x, y, z0 + 1.35 * h),
                    (0.30 * h, 0.28 * h, 0.30 * h), head_mat or C.M_WHITE, seg=16)
    parts = {"body": body, "head": head}
    if cap_mat is not None:
        parts["cap"] = C.cylinder(prefix + "_Cap", (x, y, z0 + 1.62 * h),
                                  (0, 0, 0), 0.30 * h, 0.10 * h, cap_mat)
    return parts


def _strut(prefix, p0, p1, r, mat):
    """Thin cylinder stretched between two points (glowing strings)."""
    a, b = Vector(p0), Vector(p1)
    d = b - a
    rot = d.to_track_quat("Z", "Y").to_euler()
    return C.cylinder(prefix, (a + b) / 2, rot, r, d.length, mat)


def _arrow_x(prefix, x, y, z, length, material):
    """Horizontal arrow pointing +X (screen-left = backwards)."""
    shaft = C.cylinder(prefix + "_Shaft", (x, y, z), (0, math.radians(90), 0),
                       0.09, length, material)
    head = C.cone(prefix + "_Head", (x + length / 2 + 0.25, y, z),
                  (0, math.radians(90), 0), 0.28, 0.6, material)
    return [shaft, head]


def _dial(prefix, x, y, z, radius, pal):
    """Round gauge facing the camera (+Y): cream face + lime rim + pin +
    lime needle. Returns (pin, needle); rotate the pin about Y to swing."""
    C.cylinder(prefix + "_Face", (x, y, z), (math.radians(90), 0, 0),
               radius, 0.15, pal["cream"])
    rim = C.torus(prefix + "_Rim", (x, y + 0.09, z), pal["lime"],
                  major=radius, minor=0.06)
    rim.rotation_euler = (math.radians(90), 0, 0)
    pin = C.sphere(prefix + "_Pin", (x, y + 0.12, z), (0.09, 0.09, 0.09), pal["char"], seg=10)
    needle = C.box(prefix + "_Needle", (x, y + 0.14, z + radius * 0.55),
                   (0.05, 0.02, radius * 0.55), pal["lime"])
    C.parent_to(needle, pin)
    return pin, needle


def _puppet(prefix, x, y, z0, pal, h=1.0, bar_z=None):
    """Marionette: cream head + charcoal body, hung from a top bar by
    glowing lime strings (head + both hands). bar_z must match the bar
    object placed in the set, else the strings hang from mid-air."""
    parts = _fig(prefix, x, y, z0, pal["char2"], h=h, head_mat=pal["cream"])
    if bar_z is None:
        bar_z = z0 + 2.6 * h + 1.6
    _strut(prefix + "_StringHead", (x - 0.5, y, bar_z), (x, y, z0 + 1.62 * h), 0.02, pal["lime"])
    _strut(prefix + "_StringHandL", (x - 0.9, y, bar_z), (x - 0.35 * h, y, z0 + 0.95 * h), 0.02, pal["lime"])
    _strut(prefix + "_StringHandR", (x + 0.9, y, bar_z), (x + 0.35 * h, y, z0 + 0.95 * h), 0.02, pal["lime"])
    return parts


def _cam(ctx, fa, fb, loc_a, loc_b, tgt):
    ctx.cam_key(fa, loc_a, tgt)
    ctx.cam_key(fb, loc_b, tgt, interp="CONSTANT")


def _popup(ctx, name, body, loc, size, f_in, f_out, material):
    o = C.text_popup(name, body, loc, material, size=size)
    con = o.constraints.new(type="TRACK_TO")
    con.target = ctx.cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"
    ctx.pop(o, f_in, f_out)
    return o


def build(ctx):
    # ================= CHAPTER 11 — polygraph (x=1000) =================
    P11 = _pal("11")
    X11 = 1000
    s1a, s1b = 12031, 12410
    s2a, s2b = 12411, 12790
    s3a, s3b = 12791, 13170
    _office(X11, "11", P11)
    # detective case desk, left of frame, with stacked case files
    C.box("C11_Desk", (X11 - 2.6, -1.6, 0.75), (1.6, 0.9, 0.75), P11["char2"])
    for i in range(4):
        C.box(f"C11_File{i}", (X11 - 2.6, -1.6, 1.6 + i * 0.14),
              (0.9, 0.6, 0.06), P11["cream"] if i % 2 else P11["lime_soft"])
    # big mirror on the back wall, right: the reflection nerd stands with
    # arms crossed — a slightly different version of the same scene
    _mirror("C11_Mirror", X11 + 2.4, -2.9, 3.2, 3.0, 3.6, P11)
    refl11 = _fig("C11_Reflection", X11 + 2.4, -2.5, 2.25, P11["cream"], h=0.85,
                  head_mat=P11["cream"])
    C.box("C11_ReflFile", (X11 + 2.8, -2.45, 2.6), (0.7, 0.06, 0.5), P11["lime"])
    C.key(refl11["body"], "rotation_euler", s1a, (0, 0, math.radians(6)))
    nerd11 = C.make_nerd("C11A", (X11 - 0.8, 0.2, 0))
    ctx.park(nerd11, 1, X11)
    ctx.standing(nerd11, s1a, X11 - 0.8, 0.2)
    ctx.standing(nerd11, s1b, X11 - 0.8, 0.2)
    ctx.park(nerd11, s1b + 1, X11)
    ctx.lip(nerd11, s1a, s1b)
    # LOW angle from the right, drifting in — not the standard 3/4 push
    _cam(ctx, s1a, s1b, (X11 + 6.5, 10.5, 2.8), (X11 + 5.0, 8.5, 2.6),
         (X11 - 0.5, -1.2, 1.7))
    _popup(ctx, "C11_QMark", "?", (X11 + 1.2, -1.2, 4.4), 1.6,
           ctx.word_frame("polygraph", 12253), s1b, P11["lime"])

    # --- ch11 illustration A: the polygraph machine, macro (x=1040) ---
    X11A = 1040
    _illus(X11A, "11A", P11)
    # machine on the case desk, filling the frame diagonally
    C.box("C11A_Desk", (X11A - 0.5, 0, 1.0), (2.8, 1.1, 0.12), P11["char2"])
    for lx, ly in [(-2.9, -0.9), (-2.9, 0.9), (1.9, -0.9), (1.9, 0.9)]:
        C.cylinder(f"C11A_DeskLeg{lx}_{ly}", (X11A + lx, ly, 0.5), (0, 0, 0),
                   0.09, 1.0, P11["char2"])
    C.rbox("C11A_Machine", (X11A - 0.8, -0.4, 1.65), (2.4, 1.3, 1.1), P11["char2"], bevel=0.08)
    dial_pins = []
    for i, dx in enumerate([-1.6, -0.8, 0.0]):
        pin, _nd = _dial(f"C11A_Dial{i}", X11A + dx, 0.32, 1.9, 0.42, P11)
        dial_pins.append(pin)
    # paper strip with a wavy lime trace coming out of the machine front
    C.box("C11A_Strip", (X11A - 0.8, 1.15, 1.15), (0.7, 0.02, 1.0), P11["cream"])
    for i, (dx, dz) in enumerate([(-0.3, 0.5), (0.1, 0.2), (-0.2, -0.1),
                                  (0.25, -0.35), (-0.1, -0.6)]):
        C.sphere(f"C11A_Trace{i}", (X11A - 0.8 + dx, 1.18, 1.15 + dz),
                 (0.09, 0.05, 0.09), P11["lime"], seg=8)
    # the three things it measures, on the desk: heart, lungs, sweat
    heart = C.sphere("C11A_Heart", (X11A - 2.2, 0.2, 1.45), (0.32, 0.3, 0.32), P11["cream"], seg=16)
    C.cone("C11A_HeartTip", (X11A - 2.2, 0.2, 1.05), (math.radians(180), 0, 0),
           0.3, 0.45, P11["cream"])
    C.sphere("C11A_HeartCore", (X11A - 2.2, 0.35, 1.45), (0.16, 0.16, 0.16), P11["lime"], seg=10)
    for sx in (-1, 1):
        C.sphere(f"C11A_Lung{'L' if sx < 0 else 'R'}",
                 (X11A - 0.8 + sx * 0.45, 0.2, 1.45), (0.28, 0.22, 0.42), P11["lime_soft"], seg=16)
    for i, dx in enumerate([-0.2, 0.15, 0.45]):
        C.sphere(f"C11A_Sweat{i}", (X11A + 0.9 + dx, 0.2, 1.5), (0.13, 0.13, 0.16), P11["lime"], seg=10)
    # seated suspect wired to the machine with lime wires; a mirror behind
    # him shows his reflection sweating (different version of the scene)
    C.box("C11A_ChairSeat", (X11A + 2.6, 0.3, 0.55), (0.7, 0.6, 0.1), P11["char2"])
    C.box("C11A_ChairBack", (X11A + 2.6, -0.25, 1.1), (0.7, 0.1, 1.1), P11["char2"])
    _fig("C11A_Suspect", X11A + 2.6, 0.3, 0.55, P11["char2"], h=1.0, head_mat=P11["cream"])
    for wz in (1.5, 1.8):
        C.cylinder(f"C11A_Wire{wz}", (X11A + 1.0, 0.1, wz), (0, math.radians(90), 0),
                   0.025, 3.4, P11["lime"])
    _mirror("C11A_Mirror", X11A + 2.6, -2.9, 3.4, 1.8, 2.6, P11, frame="char")
    for pin in dial_pins:
        C.key(pin, "rotation_euler", s2a, (0, math.radians(-35), 0))
        C.key(pin, "rotation_euler", s2b, (0, math.radians(50), 0))
    C.key(heart, "scale", s2a, (0.32, 0.3, 0.32))
    C.key(heart, "scale", (s2a + s2b) // 2, (0.40, 0.38, 0.40))
    C.key(heart, "scale", s2b, (0.32, 0.3, 0.32))
    # macro framing: machine fills the frame, diagonal composition
    _cam(ctx, s2a, s2b, (X11A + 3.0, 8.5, 4.4), (X11A + 2.2, 6.8, 3.9),
         (X11A - 0.5, -0.3, 1.9))

    # --- ch11 illustration B: fear vs lie, two mirrors (x=1080) ---
    X11B = 1080
    _illus(X11B, "11B", P11)
    # left mirror BIG (fear), right mirror SMALL (lie); each reflection
    # face differs: fear sweats, lie stays calm — same needles below
    _mirror("C11B_MirrorFear", X11B - 2.2, -2.9, 3.0, 3.2, 3.4, P11)
    _mirror("C11B_MirrorLie", X11B + 2.4, -2.9, 2.6, 2.0, 2.4, P11, frame="char")
    fear_face = _fig("C11B_FearFace", X11B - 2.2, -2.5, 1.98, P11["cream"], h=0.9,
                     head_mat=P11["cream"])
    for i, dx in enumerate([-0.35, 0.35]):
        C.sphere(f"C11B_FearSweat{i}", (X11B - 2.2 + dx, -2.45, 3.1),
                 (0.11, 0.11, 0.14), P11["lime"], seg=10)
    _fig("C11B_LieFace", X11B + 2.4, -2.5, 1.85, P11["cream"], h=0.7, head_mat=P11["cream"])
    pin_f, _ = _dial("C11B_GaugeFear", X11B - 2.2, -1.2, 1.15, 0.85, P11)
    pin_l, _ = _dial("C11B_GaugeLie", X11B + 2.4, -1.2, 1.15, 0.85, P11)
    # examiner silhouette between the mirrors, shrugging at both dials
    _fig("C11B_Examiner", X11B + 0.1, 0.6, 0.0, P11["char"], h=1.15, head_mat=P11["cream"])
    for pin in (pin_f, pin_l):
        C.key(pin, "rotation_euler", s3a, (0, math.radians(-30), 0))
        C.key(pin, "rotation_euler", s3b, (0, math.radians(55), 0))
    # shot from the opposite side (camera on screen-left) — asymmetric
    _cam(ctx, s3a, s3b, (X11B - 3.5, 11.5, 5.0), (X11B - 2.5, 9.2, 4.6),
         (X11B + 0.5, -1.0, 2.4))

    # ================= CHAPTER 12 — spy test + social glue (x=1100) =================
    P12 = _pal("12")
    X12 = 1100
    s1a, s1b = 13171, 13570
    s2a, s2b = 13571, 13970
    s3a, s3b = 13971, 14370
    _office(X12, "12", P12)
    # HIGH-ANGLE case desk: a big stack of charcoal case files with 10
    # lime-tabbed spy files hidden in it; lime magnifier ring over one
    C.box("C12_Desk", (X12, 0.6, 0.8), (3.4, 1.8, 0.16), P12["char2"])
    for i in range(10):
        C.box(f"C12_File{i}", (X12 - 1.2 + (i % 5) * 0.55, 0.2 + (i // 5) * 0.8, 1.0),
              (0.45, 0.3, 0.06), P12["cream"])
    for i, (fx, fy) in enumerate([(-0.9, 0.2), (0.3, 1.0), (1.1, 0.3)]):
        C.box(f"C12_SpyFile{i}", (X12 + fx, fy, 1.05), (0.45, 0.3, 0.07), P12["lime"])
    ring12 = C.torus("C12_Magnifier", (X12 + 0.3, 1.0, 1.35), P12["lime"], major=0.55, minor=0.06)
    ring12.rotation_euler = (math.radians(90), 0, 0)
    nerd12 = C.make_nerd("C12A", (X12 - 1.5, -1.2, 0))
    ctx.park(nerd12, 1, X12)
    ctx.standing(nerd12, s1a, X12 - 1.5, -1.2)
    ctx.standing(nerd12, s1b, X12 - 1.5, -1.2)
    ctx.park(nerd12, s1b + 1, X12)
    ctx.lip(nerd12, s1a, s1b)
    # HIGH angle looking down at the desk, not eye-level 3/4
    _cam(ctx, s1a, s1b, (X12 + 1.0, 8.0, 8.0), (X12 + 0.5, 6.8, 7.0),
         (X12, -0.5, 0.8))

    # --- ch12 illustration A: hall of mirrors crowd (x=1140) ---
    X12A = 1140
    _illus(X12A, "12A", P12)
    # three tall mirrors on the back wall, each reflecting a DIFFERENT
    # slice of the crowd (figures posed/tilted differently in front of each)
    for i, mx in enumerate([-3.4, 0.0, 3.4]):
        _mirror(f"C12A_Mirror{i}", X12A + mx, -2.9, 3.0, 2.2, 3.4, P12,
                frame="lime" if i == 1 else "char")
        rf = _fig(f"C12A_Refl{i}", X12A + mx, -2.5, 2.12, P12["cream"], h=0.8,
                  head_mat=P12["cream"])
        C.key(rf["body"], "rotation_euler", s2a, (0, 0, math.radians(-8 + i * 8)))
    # crowd: 10 x 6 charcoal figures, 10 of them LIME spies hidden among them
    spy_slots = {(1, 1), (3, 0), (4, 3), (6, 2), (7, 5), (8, 1),
                 (2, 4), (5, 5), (9, 3), (0, 2)}
    for ix in range(10):
        for iy in range(6):
            fx = X12A - 4.0 + ix * 0.89
            fy = -1.6 + iy * 0.42
            fm = P12["lime"] if (ix, iy) in spy_slots else P12["char2"]
            C.capsule(f"C12A_Crowd{ix}_{iy}", (fx, fy, 0.45), (0, 0, 0),
                      0.15, 0.5, fm)
            C.sphere(f"C12A_CrowdHead{ix}_{iy}", (fx, fy, 0.95),
                     (0.16, 0.16, 0.16), fm, seg=10)
    # front pens: lime pen holds 8 caught spies, charcoal pen holds the
    # failed loyal employees — the trade-off, side by side, low in frame
    for i in range(8):
        fx = X12A - 2.6 + (i % 4) * 0.7
        fy = 1.8 + (i // 4) * 0.7
        C.capsule(f"C12A_Caught{i}", (fx, fy, 0.45), (0, 0, 0), 0.15, 0.5, P12["lime"])
        C.sphere(f"C12A_CaughtHead{i}", (fx, fy, 0.95), (0.16, 0.16, 0.16), P12["lime"], seg=10)
    for i in range(20):
        fx = X12A + 1.2 + (i % 5) * 0.7
        fy = 1.8 + (i // 5) * 0.7
        C.capsule(f"C12A_Failed{i}", (fx, fy, 0.45), (0, 0, 0), 0.15, 0.5, P12["char2"])
        C.sphere(f"C12A_FailedHead{i}", (fx, fy, 0.95), (0.16, 0.16, 0.16), P12["char2"], seg=10)
    C.box("C12A_PenLime", (X12A - 2.25, 2.15, 0.06), (1.55, 1.05, 0.06), P12["lime"])
    C.box("C12A_PenChar", (X12A + 2.6, 2.15, 0.06), (1.9, 1.35, 0.06), P12["char2"])
    _cam(ctx, s2a, s2b, (X12A + 1.0, 13.5, 5.5), (X12A + 0.8, 10.8, 4.9),
         (X12A, -0.3, 2.2))
    _popup(ctx, "C12_Bang", "!", (X12A, -0.5, 5.6), 1.8,
           ctx.word_frame("walk", 13744), s2b, P12["lime"])

    # --- ch12 illustration B: puppet theater dinner (x=1180) ---
    X12B = 1180
    _illus(X12B, "12B", P12)
    # theater: charcoal curtains at both sides + lime valance on top
    for sx in (-1, 1):
        cur = C.box(f"C12B_Curtain{'L' if sx < 0 else 'R'}",
                    (X12B + sx * 4.6, -1.0, 2.8), (0.9, 0.5, 2.8), P12["char"])
        cur.rotation_euler = (0, 0, math.radians(-12 * sx))
    C.box("C12B_Valance", (X12B, -1.2, 4.6), (4.6, 0.4, 0.5), P12["lime"])
    # top bar the strings hang from
    C.cylinder("C12B_Bar", (X12B, 0, 4.6), (0, math.radians(90), 0), 0.08, 7.0, P12["char2"])
    # dinner table with pot; the two puppets sit behind it, strings up
    C.box("C12B_TableTop", (X12B, 0.9, 1.05), (2.4, 0.9, 0.12), P12["char2"])
    for lx, ly in [(-2.1, 0.2), (-2.1, 1.6), (2.1, 0.2), (2.1, 1.6)]:
        C.cylinder(f"C12B_TableLeg{lx}_{ly}", (X12B + lx, ly, 0.5), (0, 0, 0),
                   0.08, 1.0, P12["char2"])
    C.cylinder("C12B_Pot", (X12B, 0.9, 1.45), (0, 0, 0), 0.55, 0.5, P12["char"])
    C.sphere("C12B_Food", (X12B, 0.9, 1.72), (0.45, 0.45, 0.15), P12["cream"], seg=16)
    steam = []
    for i, dx in enumerate([-0.25, 0.0, 0.25]):
        p = C.sphere(f"C12B_Steam{i}", (X12B + dx, 0.9, 1.9), (0.13, 0.13, 0.13), P12["cream"], seg=10)
        steam.append(p)
        C.key(p, "location", s3a, (X12B + dx, 0.9, 1.9))
        C.key(p, "location", s3b, (X12B + dx, 0.9, 3.1))
        C.key(p, "scale", s3a, (0.13, 0.13, 0.13))
        C.key(p, "scale", s3b, (0.03, 0.03, 0.03))
    # warm cream heart as a FRAMED picture on the back wall (never a
    # floating orb): the evening stays warm
    C.box("C12B_HeartFrame", (X12B, -2.85, 3.8), (0.9, 0.08, 0.8), P12["lime"])
    heart12 = C.sphere("C12B_Heart", (X12B, -2.70, 3.85), (0.4, 0.38, 0.4), P12["cream"], seg=16)
    C.cone("C12B_HeartTip", (X12B, -2.70, 3.35), (math.radians(180), 0, 0),
           0.38, 0.55, P12["cream"])
    C.key(heart12, "scale", s3a, (0.4, 0.38, 0.4))
    C.key(heart12, "scale", (s3a + s3b) // 2, (0.48, 0.45, 0.48))
    C.key(heart12, "scale", s3b, (0.4, 0.38, 0.4))
    # two marionettes at the table: the nerd-puppet + the friend-puppet,
    # glowing strings up to the bar — polite lies as strings that hold
    # people together instead of pulling them apart
    C.box("C12B_Bench", (X12B, -0.7, 0.5), (2.6, 0.5, 1.0), P12["char2"])
    _puppet("C12B_PuppetNerd", X12B - 1.6, -0.7, 0.75, P12, h=1.0, bar_z=4.6)
    _puppet("C12B_PuppetFriend", X12B + 1.6, -0.7, 0.75, P12, h=1.0, bar_z=4.6)
    # shot from the theater's side aisle, not head-on
    _cam(ctx, s3a, s3b, (X12B - 3.0, 10.5, 4.0), (X12B - 2.2, 9.6, 3.8),
         (X12B + 0.5, 0, 2.6))

    # ================= CHAPTER 13 — memory price + backwards (x=1200) =================
    P13 = _pal("13")
    X13 = 1200
    s1a, s1b = 14371, 14770
    s2a, s2b = 14771, 15170
    s3a, s3b = 15171, 15570
    _office(X13, "13", P13)
    # mirror desk: nerd writes case files; the mirror shows him holding up
    # a DIFFERENT file — the reflection remembers another version
    C.box("C13_Desk", (X13 - 1.0, -1.4, 0.75), (1.8, 0.9, 0.75), P13["char2"])
    for i in range(3):
        C.box(f"C13_File{i}", (X13 - 1.0, -1.4, 1.6 + i * 0.14),
              (0.9, 0.6, 0.06), P13["cream"])
    _mirror("C13_Mirror", X13 + 2.6, -2.9, 3.2, 2.6, 3.4, P13)
    refl13 = _fig("C13_Reflection", X13 + 2.6, -2.5, 2.25, P13["cream"], h=0.85,
                  head_mat=P13["cream"])
    C.box("C13_ReflFile", (X13 + 3.0, -2.45, 2.6), (0.7, 0.06, 0.5), P13["lime"])
    nerd13 = C.make_nerd("C13A", (X13 - 1.0, 0.2, 0))
    ctx.park(nerd13, 1, X13)
    ctx.standing(nerd13, s1a, X13 - 1.0, 0.2)
    ctx.standing(nerd13, s1b, X13 - 1.0, 0.2)
    ctx.park(nerd13, s1b + 1, X13)
    ctx.lip(nerd13, s1a, s1b)
    # side profile shot, low and close — face in profile against the mirror
    _cam(ctx, s1a, s1b, (X13 + 3.5, 9.5, 3.4), (X13 + 2.6, 7.6, 3.0),
         (X13 - 1.2, -1.0, 1.6))

    # --- ch13 illustration A: tangled in your own strings (x=1240) ---
    X13A = 1240
    _illus(X13A, "13A", P13)
    # top bar + marionette at center, wrapped in MANY glowing strings:
    # every lie is one more string to remember, and they tangle
    C.cylinder("C13A_Bar", (X13A, 0, 4.8), (0, math.radians(90), 0), 0.08, 7.0, P13["char2"])
    pup13 = _puppet("C13A_Puppet", X13A, 0, 0.0, P13, h=1.1, bar_z=4.8)
    extra_strings = [((X13A - 2.5, 0, 4.8), (X13A - 0.4, 0, 1.2)),
                     ((X13A + 2.5, 0, 4.8), (X13A + 0.4, 0, 1.2)),
                     ((X13A - 1.8, 0, 4.8), (X13A + 0.3, 0, 2.2)),
                     ((X13A + 1.8, 0, 4.8), (X13A - 0.3, 0, 2.2)),
                     ((X13A - 3.0, 0, 4.8), (X13A - 0.2, 0, 0.6))]
    for i, (p0, p1) in enumerate(extra_strings):
        _strut(f"C13A_Tangle{i}", p0, p1, 0.02, P13["lime"])
    # memory files: a pile at the puppet's feet + files HANGING from strings
    for i in range(8):
        C.box(f"C13A_PileCard{i}", (X13A - 1.6 + (i % 4) * 0.8, 0.9 + (i // 4) * 0.7, 0.12),
              (0.6, 0.4, 0.05), P13["cream"] if i % 2 else P13["lime_soft"])
    for i, (hx, hz) in enumerate([(-2.2, 2.8), (-1.2, 3.4), (1.4, 3.0), (2.4, 2.4)]):
        C.box(f"C13A_HangCard{i}", (X13A + hx, 0, hz), (0.7, 0.06, 0.5), P13["cream"])
        _strut(f"C13A_HangString{i}", (X13A + hx, 0, 4.8), (X13A + hx, 0, hz + 0.3),
               0.02, P13["lime"])
    # one card slips off the pile and falls across the shot
    fall = C.box("C13A_FallCard", (X13A - 1.0, 1.2, 1.0), (0.7, 0.06, 0.5), P13["lime"])
    C.key(fall, "location", s2a, (X13A - 1.0, 1.2, 1.0))
    C.key(fall, "location", s2b, (X13A + 1.8, 1.8, 0.12))
    C.key(fall, "rotation_euler", s2a, (0, 0, 0))
    C.key(fall, "rotation_euler", s2b, (0, 0, math.radians(-50)))
    # high shot looking slightly down at the tangle
    _cam(ctx, s2a, s2b, (X13A - 2.5, 10.5, 5.2), (X13A - 1.8, 8.6, 4.6),
         (X13A + 0.3, -0.5, 2.4))

    # --- ch13 illustration B: the story told backwards (x=1280) ---
    X13B = 1280
    _illus(X13B, "13B", P13)
    # puppet theater stage: stepping stones + lime arrows pointing +X
    # (screen-left = backwards); the puppet walks backwards along them
    for i in range(5):
        sx = X13B - 3.2 + i * 1.6
        C.cylinder(f"C13B_Stone{i}", (sx, 0, 0.05), (0, 0, 0), 0.55, 0.1, P13["cream"])
        _arrow_x(f"C13B_Arrow{i}", sx - 0.1, 0, 1.0, 0.7, P13["lime"])
    C.cylinder("C13B_Bar", (X13B, 0, 4.6), (0, math.radians(90), 0), 0.08, 7.0, P13["char2"])
    # plain figure, NOT a puppet: its strings could not follow it as it
    # walks backwards across the shot — the bar + hanging strings above
    # stay as theater dressing
    sus13 = _fig("C13B_Suspect", X13B - 3.2, 0, 0.0, P13["char2"], h=1.1,
                 head_mat=P13["cream"])
    C.key(sus13["body"], "location", s3a, (X13B - 3.2, 0, 0.61))
    C.key(sus13["body"], "location", s3b, (X13B + 3.2, 0, 0.61))
    C.key(sus13["head"], "location", s3a, (X13B - 3.2, 0, 1.49))
    C.key(sus13["head"], "location", s3b, (X13B + 3.2, 0, 1.49))
    # the mirror behind shows the SAME stones with arrows pointing the
    # OTHER way — the mirror world runs the story forwards
    _mirror("C13B_Mirror", X13B, -2.9, 3.6, 4.4, 2.6, P13, frame="char")
    for i in range(3):
        mx = X13B - 1.6 + i * 1.6
        C.cylinder(f"C13B_MirrorArrow{i}", (mx, -2.5, 4.2),
                   (0, math.radians(-90), 0), 0.07, 0.6, P13["lime_soft"])
    # spool winding the strings back in as the story reverses
    C.cylinder("C13B_Spool", (X13B + 3.8, -1.6, 1.2), (0, 0, 0), 0.5, 0.8, P13["char2"])
    _cam(ctx, s3a, s3b, (X13B + 3.8, 11.0, 4.2), (X13B + 2.8, 9.0, 3.8),
         (X13B - 0.8, -0.8, 2.0))

    # ================= CHAPTER 14 — harder job, recap (x=1300) =================
    P14 = _pal("14")
    X14 = 1300
    s1a, s1b = 15571, 15970
    s2a, s2b = 15971, 16370
    s3a, s3b = 16371, 16740
    _office(X14, "14", P14)
    # tape-wall: a 3x3 grid of SMALL mirrors on the back wall — every tape
    # is a mirror, every mirror tells the story slightly differently
    for r in range(3):
        for c in range(3):
            _mirror(f"C14_Mirror{r}_{c}", X14 - 2.6 + c * 1.7, -2.9, 2.2 + r * 1.5,
                    1.3, 1.1, P14, frame="lime" if (r + c) % 2 == 0 else "char")
    # three reflection figures in front of three mirrors, poses differ
    for i, (mx, tilt, mz) in enumerate([(X14 - 2.6, -10, 2.2), (X14 - 0.9, 0, 3.7),
                                        (X14 + 0.8, 12, 5.2)]):
        rf = _fig(f"C14_Refl{i}", mx, -2.5, mz - 0.88, P14["cream"], h=0.8,
                  head_mat=P14["cream"])
        C.key(rf["body"], "rotation_euler", s1a, (0, 0, math.radians(tilt)))
    nerd14 = C.make_nerd("C14A", (X14 + 2.2, 0.2, 0))
    ctx.park(nerd14, 1, X14)
    ctx.standing(nerd14, s1a, X14 + 2.2, 0.2)
    ctx.standing(nerd14, s1b, X14 + 2.2, 0.2)
    ctx.park(nerd14, s2a, X14)
    ctx.standing(nerd14, s3a, X14 + 2.2, 0.2)
    ctx.standing(nerd14, s3b, X14 + 2.2, 0.2)
    ctx.park(nerd14, s3b + 1, X14)
    ctx.lip(nerd14, s1a, s1b)
    ctx.lip(nerd14, s3a, s3b)
    # from the far screen-left side, nerd at frame right
    _cam(ctx, s1a, s1b, (X14 - 4.0, 10.5, 4.2), (X14 - 3.0, 8.6, 3.8),
         (X14 + 1.0, -0.8, 1.8))

    # --- ch14 illustration A: 55 police watch the mirror-screen (x=1340) ---
    X14A = 1340
    _illus(X14A, "14A", P14)
    # the big mirror IS the screen: the backwards puppet plays inside it,
    # lime arrows running the wrong way along its frame
    _mirror("C14A_Screen", X14A, -2.9, 3.2, 5.6, 3.8, P14)
    for i in range(3):
        _arrow_x(f"C14A_ScreenArrow{i}", X14A - 2.4 + i * 1.4, -2.5, 4.6, 0.6, P14["lime"])
    C.cylinder("C14A_Bar", (X14A + 1.8, -2.4, 3.94), (0, math.radians(90), 0),
               0.06, 2.6, P14["char2"])
    _puppet("C14A_ScreenPuppet", X14A + 1.8, -2.4, 0.0, P14, h=0.9, bar_z=3.94)
    # two rows of officers, backs to camera, cream notebooks in hand
    for r in range(2):
        for i in range(3):
            px = X14A - 2.0 + i * 2.0
            py = 0.4 + r * 1.1
            _fig(f"C14A_Police{r}_{i}", px, py, 0.0, P14["char2"], h=1.0,
                 head_mat=P14["cream"], cap_mat=P14["lime_soft"])
            C.box(f"C14A_Notebook{r}_{i}", (px, py - 0.55, 0.75), (0.35, 0.05, 0.25), P14["cream"])
    # one standing officer at the side, leaning toward the screen
    officer = _fig("C14A_Officer", X14A + 4.2, 0.8, 0.0, P14["char2"], h=1.2,
                   head_mat=P14["cream"], cap_mat=P14["lime_soft"])
    C.key(officer["body"], "rotation_euler", s2a, (0, 0, math.radians(-18)))
    C.key(officer["body"], "rotation_euler", s2b, (0, 0, math.radians(-18)))
    _cam(ctx, s2a, s2b, (X14A + 4.5, 12.0, 5.0), (X14A + 3.4, 9.8, 4.6),
         (X14A - 0.5, -1.5, 2.4))
    _popup(ctx, "C14_Bang", "!", (X14A, -0.5, 5.8), 1.8,
           ctx.word_frame("job", 16267), s2b, P14["lime"])

    # --- ch14 illustration B: recap in the hall of mirrors (x=1380) ---
    X14B = 1380
    _office(X14B, "14B", P14)
    # three mirrors, each reflecting a DIFFERENT recap beat in front of it:
    # the nose thermometer (red top, blue bottom), the kid + toy, a police cap
    _mirror("C14B_MirrorNose", X14B - 3.0, -2.9, 3.2, 2.0, 3.0, P14)
    _mirror("C14B_MirrorKid", X14B - 0.2, -2.9, 3.2, 2.0, 3.0, P14, frame="char")
    _mirror("C14B_MirrorCop", X14B + 2.6, -2.9, 3.2, 2.0, 3.0, P14)
    thermo_red = C.mat("C14_ThermoRed", (0.85, 0.15, 0.12), 0.5,
                       emit=(0.7, 0.08, 0.06), emit_strength=0.6)
    thermo_blue = C.mat("C14_ThermoBlue", (0.15, 0.45, 0.95), 0.5,
                        emit=(0.08, 0.35, 0.85), emit_strength=0.6)
    C.cone("C14B_NoseHot", (X14B - 3.0, -2.5, 3.6), (0, math.radians(90), 0),
           0.35, 0.8, thermo_red)
    C.cone("C14B_NoseCold", (X14B - 3.0, -2.5, 2.9), (0, math.radians(90), 0),
           0.35, 0.8, thermo_blue)
    _fig("C14B_Kid", X14B - 0.2, -2.5, 2.45, P14["cream"], h=0.7, head_mat=P14["cream"])
    C.sphere("C14B_Toy", (X14B - 0.2, -1.6, 2.9), (0.3, 0.3, 0.3), P14["lime"], seg=12)
    _fig("C14B_Cop", X14B + 2.6, -2.5, 2.25, P14["cream"], h=0.85,
         head_mat=P14["cream"], cap_mat=P14["lime_soft"])
    # detail piles on the case desk: tall cream pile (truth, many details)
    # vs short charcoal pile (lie, few) + a wobbling top file
    C.box("C14B_Desk", (X14B + 1.6, 0.8, 1.0), (2.4, 0.9, 0.12), P14["char2"])
    for i in range(6):
        C.box(f"C14B_Truth{i}", (X14B + 0.8, 0.8, 1.25 + i * 0.26),
              (0.55, 0.4, 0.12), P14["cream"])
    for i in range(2):
        C.box(f"C14B_Lie{i}", (X14B + 2.6, 0.8, 1.25 + i * 0.26),
              (0.55, 0.4, 0.12), P14["char2"])
    wob = C.box("C14B_Wobble", (X14B + 2.6, 0.8, 1.85), (0.55, 0.4, 0.12), P14["lime_soft"])
    C.key(wob, "rotation_euler", s3a, (0, 0, math.radians(-12)))
    C.key(wob, "rotation_euler", (s3a + s3b) // 2, (0, 0, math.radians(14)))
    C.key(wob, "rotation_euler", s3b, (0, 0, math.radians(-12)))
    # nerd presents the piles from the left; arms slightly raised
    ctx.standing(nerd14, s3a, X14B - 1.8, 0.2)
    ctx.standing(nerd14, s3b, X14B - 1.8, 0.2)
    C.key(nerd14["armL"], "rotation_euler", s3a, (math.radians(-30), 0, math.radians(12)))
    C.key(nerd14["armL"], "rotation_euler", s3b, (math.radians(-30), 0, math.radians(12)))
    C.key(nerd14["armR"], "rotation_euler", s3a, (math.radians(-30), 0, math.radians(-12)))
    C.key(nerd14["armR"], "rotation_euler", s3b, (math.radians(-30), 0, math.radians(-12)))
    _cam(ctx, s3a, s3b, (X14B + 2.4, 10.5, 4.4), (X14B + 1.8, 8.6, 3.8),
         (X14B - 0.2, -0.4, 1.7))

    # ================= CHAPTER 15 — CTA (x=1400) =================
    P15 = _pal("15")
    X15 = 1400
    s1a, s1b = 16741, 17030
    s2a, s2b = 17031, 17320
    s3a, s3b = 17321, 17604
    _office(X15, "15", P15)
    # office doorway, right: charcoal door + lime trim. Big mirror, left,
    # reflecting an EMPTY chair — the viewer's seat, waiting for them
    C.box("C15_DoorL", (X15 + 3.4, -2.8, 2.0), (0.25, 0.15, 2.0), P15["char2"])
    C.box("C15_DoorR", (X15 + 4.8, -2.8, 2.0), (0.25, 0.15, 2.0), P15["char2"])
    C.box("C15_DoorTop", (X15 + 4.1, -2.8, 3.9), (0.85, 0.15, 0.25), P15["lime"])
    _mirror("C15_Mirror", X15 - 2.8, -2.9, 3.2, 2.6, 3.6, P15)
    C.box("C15_EmptyChairSeat", (X15 - 2.8, -2.4, 0.55), (0.7, 0.6, 0.1), P15["char2"])
    C.box("C15_EmptyChairBack", (X15 - 2.8, -2.75, 1.1), (0.7, 0.1, 1.1), P15["char2"])
    nerd15 = C.make_nerd("C15A", (X15 + 1.6, 0.2, 0))
    ctx.park(nerd15, 1, X15)
    ctx.standing(nerd15, s1a, X15 + 1.6, 0.2)
    ctx.standing(nerd15, s1b, X15 + 1.6, 0.2)
    ctx.park(nerd15, s2a, X15)
    ctx.standing(nerd15, s3a, X15 + 1.6, 0.2)
    ctx.standing(nerd15, s3b, X15 + 1.6, 0.2)
    ctx.park(nerd15, s3b + 1, X15)
    ctx.lip(nerd15, s1a, s1b)
    ctx.lip(nerd15, s3a, s3b)
    # nerd at frame right, mirror + empty chair at frame left
    _cam(ctx, s1a, s1b, (X15 - 3.5, 10.5, 3.8), (X15 - 2.6, 8.6, 3.4),
         (X15 + 1.2, -0.6, 1.6))

    # --- ch15 illustration A: the smallest lie, evidence tray (x=1440) ---
    X15A = 1440
    _illus(X15A, "15A", P15)
    # macro on the evidence tray: the tiniest lie is a small coiled lime
    # thread under the magnifier ring, next to a BIG cream heart — did the
    # little lie actually help? Empty cream bubble: tell me in the comments
    C.box("C15A_Tray", (X15A - 0.6, 0, 0.9), (2.2, 1.4, 0.12), P15["char2"])
    tiny = C.torus("C15A_TinyLie", (X15A - 1.2, 0, 1.15), P15["lime"], major=0.22, minor=0.05)
    tiny.rotation_euler = (math.radians(90), 0, 0)
    ring15 = C.torus("C15A_Magnifier", (X15A - 1.2, 0.1, 1.5), P15["lime"], major=0.75, minor=0.07)
    ring15.rotation_euler = (math.radians(90), 0, 0)
    C.cylinder("C15A_HeartPedestal", (X15A + 1.8, -0.4, 0.7), (0, 0, 0), 0.6, 1.4, P15["char2"])
    heart15 = C.sphere("C15A_Heart", (X15A + 1.8, -0.4, 2.4), (0.75, 0.7, 0.75), P15["cream"], seg=20)
    C.cone("C15A_HeartTip", (X15A + 1.8, -0.4, 1.55), (math.radians(180), 0, 0),
           0.7, 0.85, P15["cream"])
    C.key(heart15, "scale", s2a, (0.75, 0.7, 0.75))
    C.key(heart15, "scale", (s2a + s2b) // 2, (0.88, 0.82, 0.88))
    C.key(heart15, "scale", s2b, (0.75, 0.7, 0.75))
    C.sphere("C15A_Bubble", (X15A - 1.6, -0.6, 3.2), (0.95, 0.35, 0.65), P15["cream"], seg=16)
    C.sphere("C15A_BubbleDot1", (X15A - 1.2, -0.5, 2.7), (0.16, 0.16, 0.16), P15["cream"], seg=10)
    C.sphere("C15A_BubbleDot2", (X15A - 1.4, -0.5, 2.35), (0.11, 0.11, 0.11), P15["cream"], seg=10)
    # macro framing, close and low
    _cam(ctx, s2a, s2b, (X15A + 2.0, 8.5, 4.4), (X15A + 1.5, 7.0, 3.9),
         (X15A - 0.6, -0.2, 2.0))

    # --- ch15 illustration B: payoff in the mirrors (x=1480) ---
    X15B = 1480
    _office(X15B, "15B", P15)
    # mirror wall, left two-thirds: the BIG mirror will carry "+ FOLLOW";
    # the small mirror reflects a sleepy face — the bored video, waiting
    _mirror("C15B_MirrorBig", X15B - 2.0, -2.9, 3.2, 3.4, 3.8, P15)
    _mirror("C15B_MirrorSmall", X15B + 1.8, -2.9, 2.8, 1.8, 2.4, P15, frame="char")
    for sx in (-1, 1):
        C.sphere(f"C15B_SleepyEye{'L' if sx < 0 else 'R'}",
                 (X15B + 1.8 + sx * 0.28, -2.45, 3.1), (0.09, 0.03, 0.05), P15["char"], seg=10)
    C.sphere("C15B_SleepyMouth", (X15B + 1.8, -2.45, 2.5), (0.08, 0.03, 0.1), P15["char"], seg=10)
    # nerd at the RIGHT edge, arms up in a shrug, stays to the very end
    ctx.standing(nerd15, s3a, X15B + 3.4, 0.2)
    ctx.standing(nerd15, s3b, X15B + 3.4, 0.2)
    C.key(nerd15["armL"], "rotation_euler", s3a, (math.radians(-60), 0, math.radians(12)))
    C.key(nerd15["armL"], "rotation_euler", s3b, (math.radians(-60), 0, math.radians(12)))
    C.key(nerd15["armR"], "rotation_euler", s3a, (math.radians(-60), 0, math.radians(-12)))
    C.key(nerd15["armR"], "rotation_euler", s3b, (math.radians(-60), 0, math.radians(-12)))
    _cam(ctx, s3a, s3b, (X15B - 4.0, 10.5, 4.0), (X15B - 3.0, 8.6, 3.6),
         (X15B + 1.0, -0.8, 2.0))
    # "+ FOLLOW" pops INSIDE the big mirror (off-center left), at "follow"
    _popup(ctx, "C15_Follow", "+ FOLLOW", (X15B - 2.0, -2.4, 3.2), 0.8,
           ctx.word_frame("follow", 17533), s3b, P15["lime"])
