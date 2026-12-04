# sets_ch11_15.py — long-009 "Why Do We Get Bored?" chapters 11-15.
# ANTI-TEMPLATE REDESIGN (Shanty 2 Des 20:36 WIB, HARGA MATI): this video's
# own look ONLY — a grey waiting room where the chairs stretch like taffy
# and the clock hands crawl, a GIANT PHONE BOOK the size of a building,
# a VENDING MACHINE that spits out a glowing lightbulb, a maze of
# identical grey doors that all open onto the same empty room, a HAMSTER
# WHEEL of identical grey days. Palette SLATE GREY + SIGNAL YELLOW +
# DEEP PETROL BLUE + WARM PAPER WHITE — NO 051 indigo/amber (M_WALL /
# M_FLOOR never used), no long-010 detective office / mirrors / puppets,
# no long-001..008 setting, no generic diagram, no repeated symmetric
# center framing. Every chapter: different environment + composition + idea.
#   ch11: waiting-room stage + giant phone book, 90 people in 3 pens,
#         daydreaming nerd lying on the open book, thought bubbles + bulb.
#   ch12: maze of identical grey doors, 28-question paper stack, sliding
#         brains on a ramp, danger at work: medical monitor + long-haul truck.
#   ch13: two giant physical levers on stage, hot stove signal + hamster
#         wheel, attention lever (harder challenge) vs meaning lever (goal).
#   ch14: daydreaming on purpose (sitting nerd + bulb), the idea vending
#         machine, the CTA question in a giant empty comment bubble.
#   ch15: nostalgia photo album (cross-promo to long-008), arrow to the
#         glowing nostalgia screen, payoff bulb + "+ FOLLOW".
# 036 structure only: nerd performs, hard cut to illustration of exactly
# what the VO says that second. Hard cuts, camera moving 80%+, lens 40,
# camera looks -Y (screen-right = -X). No subtitles, no music.
# X-band: chapter N at X0=(N-1)*100; stage at X0, illustration A at X0+40,
# illustration B at X0+80. All object names prefixed C{NN}_.
# All state-change keys land ON the camera-cut frame (051 lessons: never key
# two camera states on one frame; never pop 1 frame early).
# Frame ranges from timings.json (SOURCE OF TRUTH): ch11 f11920-13071,
# ch12 f13072-14342, ch13 f14343-15407, ch14 f15408-16460, ch15 f16461-16821.
# Shot splits at SENTENCE boundaries, frames from word counts (VO pace
# ~2.55 words/s). c15 has only 2 sentences, so shot 1/2 split sentence 1
# at the comma after "backward" (word 16 of 32).
# Pop-up note: "daydreaming" first occurs at f12738 (inside ch11 shot 2),
# so the ch11 "!" keys off "wandering" (f12861, inside shot 3) instead.
import math

from mathutils import Vector

import common as C

SHOTS = [
    (11920, 12307, "ch11 stage phone book hook"),
    (12308, 12750, "ch11 phone book 90 people 3 groups"),
    (12751, 13071, "ch11 daydreaming sets it loose"),
    (13072, 13507, "ch12 stage doors scale"),
    (13508, 13993, "ch12 28 questions sliding brains"),
    (13994, 14342, "ch12 danger monitor truck"),
    (14343, 14682, "ch13 stage two levers"),
    (14683, 15010, "ch13 hot stove hamster wheel"),
    (15011, 15407, "ch13 attention vs meaning levers"),
    (15408, 15737, "ch14 stage wander on purpose"),
    (15738, 16078, "ch14 vending machine idea"),
    (16079, 16460, "ch14 CTA most boring thing"),
    (16461, 16591, "ch15 stage nostalgia album"),
    (16592, 16723, "ch15 arrow watch nostalgia next"),
    (16724, 16821, "ch15 payoff follow"),
]


def _pal(tag):
    """This video's palette, chapter-prefixed (never 051 M_WALL/M_FLOOR)."""
    return {
        "slate": C.mat(f"C{tag}_Slate", (0.32, 0.34, 0.38), 0.9),
        "slate2": C.mat(f"C{tag}_SlateDark", (0.20, 0.21, 0.24), 0.9),
        "slate3": C.mat(f"C{tag}_SlateLight", (0.48, 0.50, 0.54), 0.85),
        "yellow": C.mat(f"C{tag}_SignalYellow", (0.98, 0.78, 0.08), 0.5,
                        emit=(0.95, 0.70, 0.05), emit_strength=1.0),
        "yellow_soft": C.mat(f"C{tag}_YellowSoft", (0.95, 0.82, 0.35), 0.6),
        "petrol": C.mat(f"C{tag}_Petrol", (0.05, 0.28, 0.36), 0.7),
        "petrol2": C.mat(f"C{tag}_PetrolDeep", (0.03, 0.18, 0.24), 0.75),
        "paper": C.mat(f"C{tag}_PaperWhite", (0.96, 0.93, 0.86), 0.85),
    }


def _stage(x0, tag, pal):
    """Grey waiting-room stage: slate floor/walls, petrol accent panel,
    signal-yellow trim. NOT a bedroom: no bed, no bookshelf, no pictures."""
    C.box(f"C{tag}_Floor", (x0, 0, -0.1), (6, 5, 0.1), pal["slate2"])
    C.box(f"C{tag}_BackWall", (x0, -3, 3.0), (6, 0.15, 3.0), pal["slate"])
    C.box(f"C{tag}_LeftWall", (x0 - 5.9, 0, 3.0), (0.15, 5, 3.0), pal["slate2"])
    C.box(f"C{tag}_PetrolPanel", (x0 + 2.0, -2.9, 3.0), (1.8, 0.06, 2.6), pal["petrol"])
    C.box(f"C{tag}_YellowTrim", (x0, -2.85, 0.25), (6, 0.08, 0.12), pal["yellow"])
    for sx in (-1, 1):
        C.box(f"C{tag}_Strip{'L' if sx < 0 else 'R'}", (x0 + sx * 5.2, -2.85, 3.0),
              (0.08, 0.06, 1.4), pal["yellow"])
    C.point_light(f"C{tag}_StageLight", (x0, 3.0, 5.0), 380, color=(1.0, 0.95, 0.82))
    C.point_light(f"C{tag}_CeilFill", (x0, 0, 5.5), 150, color=(1.0, 0.95, 0.85))


def _illus(xc, tag, pal):
    """Illustration space: slate floor + tall back wall + yellow trim."""
    C.box(f"C{tag}_Floor", (xc, 0, -0.1), (6, 5, 0.1), pal["slate2"])
    C.box(f"C{tag}_BackWall", (xc, -3, 3.5), (6, 0.15, 3.5), pal["slate"])
    C.box(f"C{tag}_YellowTrim", (xc, -2.85, 0.25), (6, 0.08, 0.12), pal["yellow"])
    for sx in (-1, 1):
        C.box(f"C{tag}_Strip{'L' if sx < 0 else 'R'}", (xc + sx * 5.2, -2.85, 3.4),
              (0.08, 0.06, 1.6), pal["yellow"])
    C.point_light(f"C{tag}_Light", (xc, 3.5, 5.5), 420, color=(1.0, 0.95, 0.82))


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
    """Thin cylinder stretched between two points."""
    a, b = Vector(p0), Vector(p1)
    d = b - a
    rot = d.to_track_quat("Z", "Y").to_euler()
    return C.cylinder(prefix, (a + b) / 2, rot, r, d.length, mat)


def _clock(prefix, x, y, z, radius, pal):
    """Round clock facing the camera (+Y): paper face + petrol rim + pin +
    hands. Returns (hour_pin, minute_pin); rotate a pin about Y to move."""
    C.cylinder(prefix + "_Face", (x, y, z), (math.radians(90), 0, 0),
               radius, 0.12, pal["paper"])
    rim = C.torus(prefix + "_Rim", (x, y + 0.08, z), pal["petrol"],
                  major=radius, minor=0.06)
    rim.rotation_euler = (math.radians(90), 0, 0)
    hour_pin = C.sphere(prefix + "_HourPin", (x, y + 0.10, z),
                        (0.09, 0.09, 0.09), pal["slate2"], seg=10)
    hour_hand = C.box(prefix + "_HourHand", (x, y + 0.12, z + radius * 0.30),
                      (0.05, 0.02, radius * 0.30), pal["slate2"])
    C.parent_to(hour_hand, hour_pin)
    min_pin = C.sphere(prefix + "_MinPin", (x, y + 0.13, z),
                       (0.07, 0.07, 0.07), pal["yellow"], seg=10)
    min_hand = C.box(prefix + "_MinHand", (x, y + 0.15, z + radius * 0.42),
                     (0.04, 0.02, radius * 0.42), pal["yellow"])
    C.parent_to(min_hand, min_pin)
    return hour_pin, min_pin


def _bulb(prefix, x, y, z, pal, r=0.4, light=False):
    """Signal-yellow lightbulb, the recurring 'idea' motif: glowing glass
    sphere + petrol screw base. Optional point light for hero bulbs."""
    glass = C.sphere(prefix + "_Glass", (x, y, z), (r, r, r), pal["yellow"], seg=20)
    base = C.cylinder(prefix + "_Base", (x, y, z - r * 0.95), (0, 0, 0),
                      r * 0.45, r * 0.5, pal["petrol"])
    C.parent_to(base, glass)
    if light:
        li = C.point_light(prefix + "_Light", (x, y + 0.5, z), 200,
                           color=(1.0, 0.78, 0.15))
        C.parent_to(li, glass)
    return glass


def _door(prefix, x, y, z, pal, ajar_deg=0):
    """One identical grey door: slate frame + panel, swung ajar by
    ajar_deg. Behind it, the same empty room: a paper panel + tiny chair."""
    C.box(prefix + "_FrameTop", (x, y, z + 1.25), (0.65, 0.08, 0.12), pal["slate3"])
    for sx in (-1, 1):
        C.box(prefix + f"_Frame{'L' if sx < 0 else 'R'}",
              (x + sx * 0.6, y, z), (0.08, 0.08, 1.25), pal["slate3"])
    C.box(prefix + "_EmptyRoom", (x, y - 0.07, z), (0.5, 0.04, 1.15), pal["paper"])
    C.box(prefix + "_RoomChairSeat", (x - 0.1, y - 0.02, z - 0.45),
          (0.22, 0.04, 0.14), pal["slate3"])
    C.box(prefix + "_RoomChairBack", (x - 0.1, y - 0.02, z - 0.15),
          (0.22, 0.04, 0.28), pal["slate3"])
    panel = C.box(prefix + "_Panel", (x, y, z), (0.5, 0.06, 1.15), pal["slate"])
    panel.rotation_euler = (0, 0, math.radians(ajar_deg))
    C.sphere(prefix + "_Knob", (x + 0.35, y + 0.06, z - 0.1),
             (0.07, 0.07, 0.07), pal["yellow"], seg=10)
    return panel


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
    # ================= CHAPTER 11 — the phone book study (x=1000) =================
    P11 = _pal("11")
    X11 = 1000
    s1a, s1b = 11920, 12307
    s2a, s2b = 12308, 12750
    s3a, s3b = 12751, 13071
    _stage(X11, "11", P11)
    # waiting-room stage: big clock with hands that CRAWL, and two chairs
    # stretched long like taffy, tilted and drooping at the ends
    _, min11 = _clock("C11_Clock", X11 - 2.6, -2.9, 3.4, 1.1, P11)
    C.key(min11, "rotation_euler", s1a, (0, math.radians(-20), 0))
    C.key(min11, "rotation_euler", s1b, (0, math.radians(8), 0))
    for sx, cx in [(-1, X11 + 3.4), (1, X11 + 4.6)]:
        seat = C.box(f"C11_TaffySeat{'L' if sx < 0 else 'R'}",
                     (cx, 0.9, 0.55), (1.15, 0.35, 0.08), P11["slate3"])
        seat.rotation_euler = (0, 0, math.radians(8 * sx))
        back = C.box(f"C11_TaffyBack{'L' if sx < 0 else 'R'}",
                     (cx - sx * 0.9, 0.9, 1.05), (0.10, 0.35, 0.55), P11["slate3"])
        back.rotation_euler = (0, 0, math.radians(-14 * sx))
        for lx in (-0.9, 0.9):
            C.cylinder(f"C11_TaffyLeg{'L' if sx < 0 else 'R'}{lx}",
                       (cx + lx, 0.9, 0.25), (0, 0, 0), 0.06, 0.5, P11["slate2"])
    nerd11 = C.make_nerd("C11A", (X11 - 0.8, 0.2, 0))
    ctx.park(nerd11, 1, X11)
    ctx.standing(nerd11, s1a, X11 - 0.8, 0.2)
    ctx.standing(nerd11, s1b, X11 - 0.8, 0.2)
    ctx.park(nerd11, s2a, X11)
    ctx.lying(nerd11, s3a, X11 + 80, 1.6, z=0.65)
    ctx.lying(nerd11, s3b, X11 + 80, 1.6, z=0.65)
    ctx.park(nerd11, s3b + 1, X11)
    ctx.lip(nerd11, s1a, s1b)
    # LOW 3/4 from the right, drifting in — clock left, chairs right
    _cam(ctx, s1a, s1b, (X11 + 6.0, 10.0, 2.6), (X11 + 4.8, 8.2, 2.4),
         (X11 - 0.6, -1.0, 1.8))

    # --- ch11 illustration A: the GIANT PHONE BOOK + 90 people, 3 groups (x=1040) ---
    X11A = 1040
    _illus(X11A, "11A", P11)
    # the phone book the size of a building, standing at the back-left,
    # petrol cover, paper pages fanned open, numbers as a grid of tiny
    # slate tiles on the open page
    C.rbox("C11A_PhoneBook", (X11A - 1.8, -2.2, 1.9), (4.6, 0.7, 3.8),
           P11["petrol"], bevel=0.08)
    C.box("C11A_OpenPage", (X11A - 1.8, -1.75, 1.9), (2.0, 0.05, 2.6), P11["paper"])
    for r in range(8):
        for c in range(5):
            C.box(f"C11A_Number{r}_{c}",
                  (X11A - 2.5 + c * 0.36, -1.70, 0.95 + r * 0.24),
                  (0.13, 0.02, 0.08), P11["slate2"])
    for i, dz in enumerate([2.9, 3.2, 3.5]):
        page = C.box(f"C11A_FanPage{i}", (X11A - 1.8, -2.2, dz),
                     (1.8, 0.04, 0.7), P11["paper"])
        page.rotation_euler = (math.radians(-12 - i * 8), 0, 0)
    # a small figure hunched over the book, copying numbers onto a sheet
    copier = _fig("C11A_Copier", X11A - 1.8, -0.6, 0.0, P11["slate2"], h=0.9,
                  head_mat=P11["paper"])
    copier["body"].rotation_euler = (math.radians(22), 0, 0)
    copier["head"].rotation_euler = (math.radians(22), 0, 0)
    C.box("C11A_CopySheet", (X11A - 1.8, -0.9, 0.75), (0.5, 0.4, 0.04), P11["paper"])
    # 15 minutes as a physical clock: hands parked at 3 o'clock
    _, min11a = _clock("C11A_Clock15", X11A + 3.2, -2.9, 3.2, 0.9, P11)
    min11a.rotation_euler = (0, math.radians(-90), 0)
    # a pile of plastic cups (the creative task) at the right
    for i in range(6):
        C.cylinder(f"C11A_Cup{i}", (X11A + 2.8 + (i % 3) * 0.45, 0.6 + (i // 3) * 0.45,
                                    0.35 + (i % 2) * 0.3),
                   (0, 0, 0), 0.16, 0.3,
                   P11["paper"] if i % 2 else P11["petrol"])
    # study 2: 90 people in THREE pens of 30 — copied / read / did nothing.
    # The readers' pen is signal yellow (they produced the most ideas).
    pen_mats = [P11["paper"], P11["yellow"], P11["slate3"]]
    pen_xs = [X11A - 3.0, X11A + 0.0, X11A + 3.0]
    for g, (px, pm) in enumerate(zip(pen_xs, pen_mats)):
        C.box(f"C11A_PenBase{g}", (px, 1.9, 0.06), (1.55, 1.15, 0.06), pm)
        for i in range(30):
            fx = px - 1.25 + (i % 6) * 0.5
            fy = 1.15 + (i // 6) * 0.38
            C.capsule(f"C11A_Crowd{g}_{i}", (fx, fy, 0.45), (0, 0, 0),
                      0.13, 0.4, pm)
            C.sphere(f"C11A_CrowdHead{g}_{i}", (fx, fy, 0.92),
                     (0.13, 0.13, 0.13), pm, seg=10)
    # HIGH wide shot looking slightly down at the book + the three pens
    _cam(ctx, s2a, s2b, (X11A + 1.0, 12.5, 6.0), (X11A + 0.6, 10.5, 5.2),
         (X11A - 0.8, -0.6, 1.8))

    # --- ch11 illustration B: daydreaming sets it loose (x=1080) ---
    X11B = 1080
    _illus(X11B, "11B", P11)
    # the giant phone book lies flat like a bed; the nerd lies on it,
    # daydreaming (placed by the lying keys above)
    C.rbox("C11B_BookBed", (X11B, 0, 0.35), (4.5, 3.0, 0.5), P11["paper"], bevel=0.08)
    C.box("C11B_BookCover", (X11B, 0, 0.12), (4.7, 3.2, 0.1), P11["petrol"])
    # thought bubbles rising from the nerd's head, growing as they rise;
    # the biggest holds the signal-yellow idea bulb
    for i, (bx, by, bz, br) in enumerate([(X11B + 0.8, -1.2, 2.2, 0.22),
                                          (X11B + 1.2, -1.6, 3.0, 0.34),
                                          (X11B + 1.6, -1.9, 3.9, 0.55)]):
        C.sphere(f"C11B_Bubble{i}", (bx, by, bz), (br, br * 0.7, br), P11["paper"], seg=16)
    _bulb("C11B_IdeaBulb", X11B + 1.6, -1.9, 3.9, P11, r=0.38, light=True)
    # strange connections drift past: a plastic cup, a clock face, pages
    C.cylinder("C11B_FloatCup", (X11B - 2.4, -0.8, 3.4), (0, 0, 0), 0.28, 0.5, P11["petrol"])
    drift0 = C.box("C11B_FloatPage0", (X11B - 2.8, 0.4, 3.0), (0.45, 0.03, 0.6), P11["paper"])
    C.key(drift0, "location", s3a, (X11B - 2.8, 0.4, 3.0))
    C.key(drift0, "location", s3b, (X11B - 2.2, 0.4, 3.9))
    drift1 = C.box("C11B_FloatPage1", (X11B + 2.6, 0.8, 2.6), (0.45, 0.03, 0.6), P11["paper"])
    C.key(drift1, "location", s3a, (X11B + 2.6, 0.8, 2.6))
    C.key(drift1, "location", s3b, (X11B + 2.0, 0.8, 3.5))
    # low shot from screen-left, drifting in on the dreaming nerd + bulb
    _cam(ctx, s3a, s3b, (X11B - 4.5, 10.5, 3.2), (X11B - 3.2, 8.6, 2.8),
         (X11B + 0.4, -0.6, 2.0))
    _popup(ctx, "C11_Bang", "!", (X11B - 1.8, -0.5, 5.2), 1.8,
           ctx.word_frame("wandering", 12861), s3b, P11["yellow"])

    # ================= CHAPTER 12 — some brains slide off faster (x=1100) =================
    P12 = _pal("12")
    X12 = 1100
    s1a, s1b = 13072, 13507
    s2a, s2b = 13508, 13993
    s3a, s3b = 13994, 14342
    _stage(X12, "12", P12)
    # maze of identical grey doors across the stage back wall; the middle
    # one stands ajar onto the same empty room
    for i, dx in enumerate([-3.2, -1.2, 0.4]):
        _door(f"C12_Door{i}", X12 + dx, -2.85, 1.5, P12, ajar_deg=25 if i == 1 else 6)
    nerd12 = C.make_nerd("C12A", (X12 + 1.6, 0.2, 0))
    ctx.park(nerd12, 1, X12)
    ctx.standing(nerd12, s1a, X12 + 1.6, 0.2)
    ctx.standing(nerd12, s1b, X12 + 1.6, 0.2)
    ctx.park(nerd12, s1b + 1, X12)
    ctx.lip(nerd12, s1a, s1b)
    # LOW angle from the left, nerd at frame right against the doors
    _cam(ctx, s1a, s1b, (X12 - 5.5, 10.5, 3.0), (X12 - 4.2, 8.8, 2.7),
         (X12 + 0.5, -1.2, 1.7))

    # --- ch12 illustration A: 28 questions + sliding brains (x=1140) ---
    X12A = 1140
    _illus(X12A, "12A", P12)
    # FIVE identical grey doors, each ajar onto the same empty room
    for i, dx in enumerate([-3.2, -1.6, 0.0, 1.6, 3.2]):
        _door(f"C12A_Door{i}", X12A + dx, -2.85, 1.5, P12,
              ajar_deg=30 if i == 2 else (10 + i * 4))
    # the 28-question test as a physical paper stack on a desk, left
    C.box("C12A_Desk", (X12A - 3.6, 0.6, 0.8), (1.6, 0.9, 0.16), P12["petrol"])
    for i in range(28):
        C.box(f"C12A_QSheet{i}", (X12A - 3.6 + (0.06 if i % 2 else -0.06), 0.6,
                                   1.0 + i * 0.05),
              (0.55, 0.4, 0.02), P12["paper"])
    top = C.box("C12A_QTop", (X12A - 3.6, 0.6, 2.45), (0.55, 0.4, 0.02), P12["yellow_soft"])
    top.rotation_euler = (0, 0, math.radians(12))
    # attention sliding off: a ramp, six figures sliding down it toward
    # the doors; one figure stays LOCKED ON at a desk, yellow strut from
    # its head to the paper stack (attention held, not sliding)
    ramp = C.box("C12A_Ramp", (X12A + 1.8, 0.8, 1.3), (1.9, 0.9, 0.12), P12["slate3"])
    ramp.rotation_euler = (0, math.radians(-18), 0)
    for i in range(6):
        fx = X12A + 0.6 + i * 0.5
        fz = 1.9 - i * 0.28
        fig = _fig(f"C12A_Slider{i}", fx, 0.8, fz - 0.55, P12["slate2"], h=0.7,
                   head_mat=P12["paper"])
        fig["body"].rotation_euler = (0, math.radians(-18), 0)
    locked = _fig("C12A_Locked", X12A - 3.6, 1.6, 0.9, P12["petrol"], h=1.0,
                  head_mat=P12["paper"])
    _strut("C12A_Attention", (X12A - 3.6, 1.6, 2.2), (X12A - 3.6, 0.6, 2.4),
           0.03, P12["yellow"])
    # HIGH angle looking down at the stack, the ramp and the doors
    _cam(ctx, s2a, s2b, (X12A + 1.5, 12.0, 6.5), (X12A + 1.0, 10.0, 5.6),
         (X12A - 0.5, -0.8, 1.6))

    # --- ch12 illustration B: danger at work — monitor + truck (x=1180) ---
    X12B = 1180
    _illus(X12B, "12B", P12)
    # LEFT: medical monitoring — patient lying on a bed, monitor with a
    # lime-yellow trace; one trace dot pulses as the bored watcher misses it
    C.box("C12B_Bed", (X12B - 3.0, -0.6, 0.55), (1.2, 2.0, 0.25), P12["petrol"])
    patient = C.capsule("C12B_Patient", (X12B - 3.0, -0.6, 0.85),
                        (math.radians(90), 0, 0), 0.28, 1.2, P12["paper"])
    C.sphere("C12B_PatientHead", (X12B - 3.0, -1.5, 0.85), (0.26, 0.26, 0.26),
             P12["paper"], seg=16)
    C.box("C12B_MonitorStand", (X12B - 3.0, -1.9, 1.0), (0.12, 0.12, 2.0), P12["slate2"])
    C.rbox("C12B_Monitor", (X12B - 3.0, -1.9, 2.6), (1.6, 0.25, 1.2), P12["petrol2"],
           bevel=0.06)
    C.box("C12B_MonitorScreen", (X12B - 3.0, -1.78, 2.6), (1.4, 0.04, 1.0), P12["paper"])
    trace_pts = [(-0.6, 2.3), (-0.3, 2.5), (0.0, 2.9), (0.3, 2.3), (0.6, 2.5)]
    for i, (dx, dz) in enumerate(trace_pts):
        C.sphere(f"C12B_Trace{i}", (X12B - 3.0 + dx, -1.74, dz),
                 (0.09, 0.05, 0.09), P12["yellow"], seg=8)
    pulse = C.sphere("C12B_TracePulse", (X12B - 3.0, -1.74, 2.9),
                     (0.14, 0.08, 0.14), P12["yellow"], seg=10)
    C.key(pulse, "scale", s3a, (0.14, 0.08, 0.14))
    C.key(pulse, "scale", (s3a + s3b) // 2, (0.22, 0.12, 0.22))
    C.key(pulse, "scale", s3b, (0.14, 0.08, 0.14))
    watcher = _fig("C12B_Watcher", X12B - 1.4, -1.9, 0.0, P12["slate2"], h=1.0,
                   head_mat=P12["paper"], cap_mat=P12["petrol"])
    watcher["body"].rotation_euler = (math.radians(14), 0, 0)
    # RIGHT: long-haul truck on a long straight grey road, driver slumped
    C.box("C12B_Road", (X12B + 1.8, 1.9, 0.06), (3.4, 1.4, 0.06), P12["slate2"])
    for i in range(5):
        C.box(f"C12B_RoadDash{i}", (X12B + 0.2 + i * 0.7, 1.9, 0.09),
              (0.25, 0.04, 0.02), P12["yellow"])
    truck = C.rbox("C12B_Truck", (X12B + 1.0, 1.9, 1.0), (2.2, 0.9, 1.2),
                   P12["slate3"], bevel=0.06)
    cab = C.rbox("C12B_TruckCab", (X12B + 2.5, 1.9, 0.85), (0.9, 0.9, 0.9), P12["petrol"],
                 bevel=0.06)
    C.parent_to(cab, truck)
    wheels = []
    for wx, wy in [(0.3, 1.35), (1.7, 1.35), (0.3, 2.45), (1.7, 2.45)]:
        w = C.cylinder(f"C12B_Wheel{wx}_{wy}", (X12B + wx, wy, 0.35),
                       (math.radians(90), 0, 0), 0.32, 0.15, P12["slate2"])
        C.parent_to(w, truck)
        wheels.append(w)
    driver = _fig("C12B_Driver", X12B + 2.5, 1.9, 0.9, P12["slate2"], h=0.55,
                  head_mat=P12["paper"])
    driver["body"].rotation_euler = (math.radians(28), 0, 0)
    C.parent_to(driver["body"], truck)
    C.parent_to(driver["head"], truck)
    C.key(truck, "location", s3a, (X12B + 1.0, 1.9, 1.0))
    C.key(truck, "location", s3b, (X12B + 2.0, 1.9, 1.0))
    # warning triangle on the road ahead of the truck, built from struts
    _strut("C12B_WarnL", (X12B + 3.6, 1.9, 0.1), (X12B + 3.6, 1.9, 1.1), 0.05, P12["yellow"])
    _strut("C12B_WarnR", (X12B + 4.1, 1.9, 0.1), (X12B + 3.6, 1.9, 1.1), 0.05, P12["yellow"])
    _strut("C12B_WarnB", (X12B + 3.6, 1.9, 0.1), (X12B + 4.1, 1.9, 0.1), 0.05, P12["yellow"])
    # WIDE shot from the front-right: monitor left, truck right
    _cam(ctx, s3a, s3b, (X12B + 5.5, 11.0, 4.0), (X12B + 4.5, 9.5, 3.6),
         (X12B - 0.5, -0.5, 1.8))

    # ================= CHAPTER 13 — two levers: attention and meaning (x=1200) =================
    P13 = _pal("13")
    X13 = 1200
    s1a, s1b = 14343, 14682
    s2a, s2b = 14683, 15010
    s3a, s3b = 15011, 15407
    _stage(X13, "13", P13)
    # TWO GIANT PHYSICAL LEVERS on stage: petrol bases, signal-yellow
    # arms — the attention lever pulled down, the meaning lever upright
    for i, (lx, tilt) in enumerate([(-2.0, 55), (2.0, 12)]):
        C.cylinder(f"C13_LeverBase{i}", (X13 + lx, -1.5, 0.4), (0, 0, 0),
                   0.55, 0.8, P13["petrol"])
        arm = C.cylinder(f"C13_LeverArm{i}", (X13 + lx, -1.5, 1.8),
                         (math.radians(tilt), 0, 0), 0.12, 2.2, P13["yellow"])
        C.sphere(f"C13_LeverKnob{i}", (X13 + lx, -1.5 - math.sin(math.radians(tilt)) * 1.1,
                                       1.8 + math.cos(math.radians(tilt)) * 1.1),
                 (0.22, 0.22, 0.22), P13["paper"], seg=12)
    nerd13 = C.make_nerd("C13A", (X13 + 0.2, 0.2, 0))
    ctx.park(nerd13, 1, X13)
    ctx.standing(nerd13, s1a, X13 + 0.2, 0.2)
    ctx.standing(nerd13, s1b, X13 + 0.2, 0.2)
    ctx.park(nerd13, s1b + 1, X13)
    ctx.lip(nerd13, s1a, s1b)
    # 3/4 from the right, low — levers frame the nerd left and right
    _cam(ctx, s1a, s1b, (X13 + 5.5, 10.0, 3.0), (X13 + 4.2, 8.4, 2.6),
         (X13 - 0.3, -1.0, 1.8))

    # --- ch13 illustration A: hot stove signal + hamster wheel (x=1240) ---
    X13A = 1240
    _illus(X13A, "13A", P13)
    # the hot stove: petrol stove, four coils, one GLOWING yellow — a hand
    # pulls away from it across the shot (pain = the signal to move)
    C.box("C13A_Stove", (X13A - 1.8, -1.0, 0.5), (1.2, 0.9, 1.0), P13["petrol"])
    for i, (cx, cy) in enumerate([(-2.3, -1.3), (-1.3, -1.3), (-2.3, -0.7), (-1.3, -0.7)]):
        C.torus(f"C13A_Coil{i}", (X13A + cx, cy, 1.05), P13["slate3"],
                major=0.28, minor=0.05)
    hot = C.torus("C13A_HotCoil", (X13A - 1.8, -1.0, 1.05), P13["yellow"],
                  major=0.28, minor=0.06)
    hand = C.sphere("C13A_Hand", (X13A - 1.8, -0.6, 1.6), (0.22, 0.22, 0.22),
                    P13["paper"], seg=12)
    arm13a = C.capsule("C13A_Arm", (X13A - 1.8, -0.1, 1.6), (math.radians(90), 0, 0),
                       0.13, 0.7, P13["slate2"])
    C.key(hand, "location", s2a, (X13A - 1.8, -0.6, 1.6))
    C.key(hand, "location", s2b, (X13A - 1.8, 0.7, 2.1))
    C.key(arm13a, "location", s2a, (X13A - 1.8, -0.1, 1.6))
    C.key(arm13a, "location", s2b, (X13A - 1.8, 1.0, 2.1))
    # the HAMSTER WHEEL of identical grey days, right background: big
    # grey wheel, five identical day-frames on its rim, one YELLOW day
    # orbiting the rim as the wheel turns
    wheel = C.torus("C13A_Wheel", (X13A + 2.6, -2.2, 2.2), P13["slate3"],
                    major=1.6, minor=0.12)
    wheel.rotation_euler = (math.radians(90), 0, 0)
    for i in range(4):
        ang = math.radians(i * 90 + 20)
        _strut(f"C13A_Spoke{i}",
               (X13A + 2.6, -2.2, 2.2),
               (X13A + 2.6 + math.cos(ang) * 1.6, -2.2, 2.2 + math.sin(ang) * 1.6),
               0.04, P13["slate3"])
    for i in range(5):
        ang = math.radians(i * 72)
        C.box(f"C13A_Day{i}",
              (X13A + 2.6 + math.cos(ang) * 1.6, -2.15, 2.2 + math.sin(ang) * 1.6),
              (0.22, 0.06, 0.3), P13["slate"])
    day = C.box("C13A_DayYellow", (X13A + 2.6, -2.15, 3.8), (0.26, 0.06, 0.34),
                P13["yellow"])
    C.key(day, "location", s2a, (X13A + 2.6, -2.15, 3.8))
    C.key(day, "location", (s2a + s2b) // 2, (X13A + 4.2, -2.15, 2.2))
    C.key(day, "location", s2b, (X13A + 2.6, -2.15, 0.6))
    # CLOSE on the stove, wheel looming behind at the right
    _cam(ctx, s2a, s2b, (X13A + 1.0, 9.5, 3.8), (X13A + 0.5, 8.0, 3.4),
         (X13A - 1.2, -0.8, 1.6))

    # --- ch13 illustration B: the two levers in action (x=1280) ---
    X13B = 1280
    _illus(X13B, "13B", P13)
    # LEFT — the attention lever: a steep stack of books to climb, a
    # challenge dial turned up, distractions boxed away (phone in a box)
    for i in range(5):
        book = C.box(f"C13B_Book{i}", (X13B - 2.6, -0.6, 0.35 + i * 0.32),
                     (0.9 - i * 0.06, 0.6, 0.14),
                     P13["petrol"] if i % 2 else P13["paper"])
        book.rotation_euler = (0, 0, math.radians(4 * i))
    C.cylinder("C13B_DialFace", (X13B - 2.6, -2.2, 3.4), (math.radians(90), 0, 0),
               0.7, 0.12, P13["paper"])
    dial_pin = C.sphere("C13B_DialPin", (X13B - 2.6, -2.12, 3.4),
                        (0.09, 0.09, 0.09), P13["slate2"], seg=10)
    dial_needle = C.box("C13B_DialNeedle", (X13B - 2.6, -2.10, 3.4 + 0.38),
                        (0.05, 0.02, 0.38), P13["yellow"])
    C.parent_to(dial_needle, dial_pin)
    dial_pin.rotation_euler = (0, math.radians(55), 0)
    C.box("C13B_DistractBox", (X13B - 0.6, -0.6, 0.5), (0.7, 0.6, 0.9), P13["slate"])
    C.box("C13B_Phone", (X13B - 0.6, -0.6, 1.15), (0.35, 0.1, 0.6), P13["petrol2"])
    lid = C.box("C13B_BoxLid", (X13B - 0.6, -0.6, 1.05), (0.7, 0.6, 0.06), P13["slate3"])
    lid.rotation_euler = (0, math.radians(-35), 0)
    # RIGHT — the meaning lever: a paper chain links a phone-book page to
    # a glowing goal bulb on a petrol pedestal
    C.box("C13B_TaskPage", (X13B + 0.8, 0.2, 0.8), (0.6, 0.05, 0.8), P13["paper"])
    for i in range(4):
        link = C.torus(f"C13B_Chain{i}", (X13B + 1.3 + i * 0.45, 0.2, 1.2 + i * 0.35),
                       P13["yellow"], major=0.16, minor=0.04)
        link.rotation_euler = (math.radians(90), 0, math.radians(i * 25))
    C.cylinder("C13B_GoalPedestal", (X13B + 3.4, 0.2, 0.7), (0, 0, 0), 0.55, 1.4,
               P13["petrol"])
    _bulb("C13B_GoalBulb", X13B + 3.4, 0.2, 2.3, P13, r=0.55, light=True)
    C.cylinder("C13B_FlagPole", (X13B + 3.4, 0.2, 3.1), (0, 0, 0), 0.05, 1.0,
               P13["slate2"])
    C.box("C13B_Flag", (X13B + 3.4, 0.2, 3.55), (0.45, 0.03, 0.3), P13["yellow"])
    # 3/4 from the right: books left, goal bulb right
    _cam(ctx, s3a, s3b, (X13B + 4.5, 10.5, 4.2), (X13B + 3.4, 9.0, 3.8),
         (X13B - 0.4, -0.6, 2.0))

    # ================= CHAPTER 14 — let your mind wander on purpose (x=1300) =================
    P14 = _pal("14")
    X14 = 1300
    s1a, s1b = 15408, 15737
    s2a, s2b = 15738, 16078
    s3a, s3b = 16079, 16460
    _stage(X14, "14", P14)
    # nerd sits in a waiting-room chair, daydreaming ON PURPOSE: thought
    # bubbles rise to the signal-yellow bulb above him
    C.box("C14_ChairSeat", (X14 + 1.8, 0.2, 0.45), (0.7, 0.6, 0.12), P14["slate3"])
    C.box("C14_ChairBack", (X14 + 1.8, -0.25, 1.0), (0.7, 0.12, 1.1), P14["slate3"])
    C.sphere("C14_BubbleSmall", (X14 + 1.8, -0.3, 3.6), (0.2, 0.2, 0.2), P14["paper"], seg=12)
    C.sphere("C14_BubbleMid", (X14 + 1.8, -0.5, 4.1), (0.32, 0.32, 0.32), P14["paper"], seg=12)
    _bulb("C14_DaydreamBulb", X14 + 1.8, -0.6, 4.8, P14, r=0.42, light=True)
    nerd14 = C.make_nerd("C14A", (X14 + 1.8, 0.2, 0))
    ctx.park(nerd14, 1, X14)
    ctx.sitting(nerd14, s1a, X14 + 1.8, 0.2)
    ctx.sitting(nerd14, s1b, X14 + 1.8, 0.2)
    ctx.standing(nerd14, s2a, X14 + 40 + 1.8, -0.8)
    ctx.standing(nerd14, s2b, X14 + 40 + 1.8, -0.8)
    ctx.standing(nerd14, s3a, X14 + 80 + 2.6, 0.4)
    ctx.standing(nerd14, s3b, X14 + 80 + 2.6, 0.4)
    ctx.park(nerd14, s3b + 1, X14)
    ctx.lip(nerd14, s1a, s1b)
    ctx.lip(nerd14, s3a, s3b)
    C.key(nerd14["armL"], "rotation_euler", s2a, (math.radians(-50), 0, math.radians(12)))
    C.key(nerd14["armL"], "rotation_euler", s2b, (math.radians(-50), 0, math.radians(12)))
    C.key(nerd14["armR"], "rotation_euler", s2a, (math.radians(-50), 0, math.radians(-12)))
    C.key(nerd14["armR"], "rotation_euler", s2b, (math.radians(-50), 0, math.radians(-12)))
    C.key(nerd14["armL"], "rotation_euler", s3a, (math.radians(-30), 0, math.radians(12)))
    C.key(nerd14["armL"], "rotation_euler", s3b, (math.radians(-30), 0, math.radians(12)))
    C.key(nerd14["armR"], "rotation_euler", s3a, (math.radians(-30), 0, math.radians(-12)))
    C.key(nerd14["armR"], "rotation_euler", s3b, (math.radians(-30), 0, math.radians(-12)))
    # from the far screen-left side, nerd + bulb at frame right
    _cam(ctx, s1a, s1b, (X14 - 4.5, 10.5, 4.0), (X14 - 3.4, 8.8, 3.6),
         (X14 + 1.0, -0.6, 1.8))

    # --- ch14 illustration A: THE VENDING MACHINE that spits out ideas (x=1340) ---
    X14A = 1340
    _illus(X14A, "14A", P14)
    # the idea machine: petrol body, yellow front, glass window with rows
    # of glowing bulbs + a snack, coin slot at the side, dispensing tray
    C.rbox("C14A_Machine", (X14A - 0.6, -2.0, 1.8), (2.6, 1.2, 3.6),
           P14["petrol"], bevel=0.08)
    C.box("C14A_FrontPanel", (X14A - 0.6, -1.38, 1.8), (2.2, 0.06, 3.2), P14["yellow_soft"])
    C.box("C14A_Window", (X14A - 0.6, -1.34, 2.3), (1.6, 0.04, 2.0), P14["paper"])
    for r in range(3):
        for c in range(3):
            C.sphere(f"C14A_ShelfBulb{r}_{c}",
                     (X14A - 1.2 + c * 0.6, -1.30, 1.7 + r * 0.7),
                     (0.16, 0.16, 0.16), P14["yellow"], seg=10)
    C.box("C14A_Snack", (X14A - 0.6, -1.30, 1.0), (0.5, 0.06, 0.3), P14["yellow_soft"])
    C.box("C14A_CoinSlot", (X14A + 0.9, -1.38, 2.6), (0.2, 0.06, 0.5), P14["slate2"])
    C.cylinder("C14A_Coin", (X14A + 0.9, -1.30, 2.6), (math.radians(90), 0, 0),
               0.14, 0.05, P14["yellow"])
    C.box("C14A_Tray", (X14A - 0.6, -1.2, 0.45), (1.4, 0.5, 0.5), P14["slate2"])
    tray_bulb = _bulb("C14A_TrayBulb", X14A - 0.6, -1.2, 0.7, P14, r=0.38, light=True)
    C.key(tray_bulb, "location", s2a, (X14A - 0.6, -1.2, 0.7))
    C.key(tray_bulb, "location", s2b, (X14A - 0.6, -1.2, 1.9))
    # 3/4 from the left, close on the machine + the nerd feeding it a coin
    _cam(ctx, s2a, s2b, (X14A - 4.0, 9.5, 4.2), (X14A - 3.0, 8.0, 3.8),
         (X14A - 0.4, -1.2, 2.0))
    _popup(ctx, "C14_Bang", "!", (X14A + 0.5, -0.5, 5.4), 1.8,
           ctx.word_frame("enemy", 15809), s2b, P14["yellow"])

    # --- ch14 illustration B: the CTA question in an empty bubble (x=1380) ---
    X14B = 1380
    _illus(X14B, "14B", P14)
    # a GIANT EMPTY comment bubble, left — the viewer fills it in
    C.sphere("C14B_Bubble", (X14B - 1.4, -1.6, 3.4), (1.6, 0.5, 1.1), P14["paper"], seg=20)
    C.sphere("C14B_BubbleDot1", (X14B - 0.2, -1.2, 2.6), (0.18, 0.18, 0.18), P14["paper"], seg=10)
    C.sphere("C14B_BubbleDot2", (X14B + 0.3, -0.8, 2.1), (0.12, 0.12, 0.12), P14["paper"], seg=10)
    C.cone("C14B_BubbleTail", (X14B - 0.6, -1.4, 2.5), (math.radians(140), 0, 0),
           0.3, 0.7, P14["paper"])
    # the most boring things, small vignettes low in frame: a grey chair,
    # a long corridor of receding door frames, a crawling clock
    C.box("C14B_BoringChairSeat", (X14B - 2.6, 1.6, 0.4), (0.6, 0.5, 0.1), P14["slate3"])
    C.box("C14B_BoringChairBack", (X14B - 2.6, 1.3, 0.9), (0.6, 0.1, 0.9), P14["slate3"])
    for i in range(3):
        C.box(f"C14B_Corridor{i}", (X14B + 0.2 + i * 0.9, 1.8, 1.2 - i * 0.25),
              (0.7 - i * 0.15, 0.08, 1.4 - i * 0.3), P14["slate"])
    _clock("C14B_CrawlClock", X14B + 3.4, -2.9, 3.0, 0.7, P14)
    # nerd presents the bubble from the right, arms slightly raised
    _cam(ctx, s3a, s3b, (X14B + 4.5, 10.0, 4.0), (X14B + 3.6, 8.6, 3.6),
         (X14B - 0.6, -0.8, 2.2))

    # ================= CHAPTER 15 — your turn: the most boring thing ever (x=1400) =================
    P15 = _pal("15")
    X15 = 1400
    s1a, s1b = 16461, 16591
    s2a, s2b = 16592, 16723
    s3a, s3b = 16724, 16821
    _stage(X15, "15", P15)
    # giant open photo album (the nostalgia cross-promo): two paper pages
    # tilted open, memory frames rising off the page
    for sx in (-1, 1):
        page = C.box(f"C15_AlbumPage{'L' if sx < 0 else 'R'}",
                     (X15 - 1.8 + sx * 0.9, -1.6, 1.2), (0.85, 0.06, 1.9), P15["paper"])
        page.rotation_euler = (0, math.radians(18 * sx), 0)
    C.box("C15_AlbumSpine", (X15 - 1.8, -1.6, 1.1), (0.15, 0.08, 1.9), P15["petrol"])
    rise_frames = []
    for i, (fx, fz) in enumerate([(-2.6, 2.6), (-1.6, 3.0), (-1.0, 2.4)]):
        fr = C.box(f"C15_MemoryFrame{i}", (X15 + fx, -1.6, fz), (0.6, 0.05, 0.5),
                   P15["yellow"])
        rise_frames.append(fr)
        C.key(fr, "location", s1a, (X15 + fx, -1.6, fz))
        C.key(fr, "location", s1b, (X15 + fx, -1.6, fz + 0.7))
    nerd15 = C.make_nerd("C15A", (X15 + 1.8, 0.2, 0))
    ctx.park(nerd15, 1, X15)
    ctx.standing(nerd15, s1a, X15 + 1.8, 0.2)
    ctx.standing(nerd15, s1b, X15 + 1.8, 0.2)
    ctx.park(nerd15, s2a, X15)
    ctx.standing(nerd15, s3a, X15 + 80 + 3.4, 0.2)
    ctx.standing(nerd15, s3b, X15 + 80 + 3.4, 0.2)
    ctx.park(nerd15, s3b + 1, X15)
    ctx.lip(nerd15, s1a, s1b)
    ctx.lip(nerd15, s3a, s3b)
    C.key(nerd15["armL"], "rotation_euler", s3a, (math.radians(-60), 0, math.radians(12)))
    C.key(nerd15["armL"], "rotation_euler", s3b, (math.radians(-60), 0, math.radians(12)))
    C.key(nerd15["armR"], "rotation_euler", s3a, (math.radians(-60), 0, math.radians(-12)))
    C.key(nerd15["armR"], "rotation_euler", s3b, (math.radians(-60), 0, math.radians(-12)))
    # album left, nerd right — off-center, never nerd-center + text
    _cam(ctx, s1a, s1b, (X15 - 3.5, 10.5, 3.8), (X15 - 2.6, 8.8, 3.4),
         (X15 + 0.8, -0.6, 1.7))

    # --- ch15 illustration A: go watch that one next (x=1440) ---
    X15A = 1440
    _illus(X15A, "15A", P15)
    # a big paper arrow points screen-right (-X) at the glowing nostalgia
    # screen: petrol frame, paper screen, idea bulb + a record inside it
    shaft = C.cylinder("C15A_ArrowShaft", (X15A + 1.2, 0.2, 2.4),
                       (0, math.radians(90), 0), 0.14, 2.4, P15["yellow"])
    head = C.cone("C15A_ArrowHead", (X15A - 0.3, 0.2, 2.4),
                  (0, math.radians(-90), 0), 0.45, 0.9, P15["yellow"])
    C.rbox("C15A_Screen", (X15A - 2.8, -2.2, 2.6), (2.4, 0.35, 2.6), P15["petrol"],
           bevel=0.06)
    C.box("C15A_ScreenInner", (X15A - 2.8, -2.0, 2.6), (2.0, 0.06, 2.2), P15["paper"])
    _bulb("C15A_ScreenBulb", X15A - 3.1, -1.95, 3.0, P15, r=0.35)
    record = C.torus("C15A_Record", (X15A - 2.3, -1.95, 2.4), P15["slate2"],
                     major=0.4, minor=0.06)
    record.rotation_euler = (math.radians(90), 0, 0)
    C.sphere("C15A_RecordHub", (X15A - 2.3, -1.92, 2.4), (0.12, 0.12, 0.12),
             P15["yellow"], seg=10)
    play = C.cone("C15A_Play", (X15A - 2.8, -1.95, 1.7), (math.radians(90), 0, 0),
                  0.3, 0.5, P15["yellow"])
    # shot from the left so the arrow leads the eye to the screen
    _cam(ctx, s2a, s2b, (X15A + 4.0, 10.5, 4.2), (X15A + 3.0, 9.0, 3.8),
         (X15A - 1.2, -0.8, 2.2))

    # --- ch15 illustration B: payoff bulb + "+ FOLLOW" (x=1480) ---
    X15B = 1480
    _stage(X15B, "15B", P15)
    # the hero bulb, big and glowing at frame left, on a petrol pedestal
    C.cylinder("C15B_Pedestal", (X15B - 1.6, -1.4, 0.7), (0, 0, 0), 0.7, 1.4,
               P15["petrol"])
    _bulb("C15B_HeroBulb", X15B - 1.6, -1.4, 2.6, P15, r=0.9, light=True)
    # nerd at the RIGHT edge, arms up in a shrug, stays to the very end
    _cam(ctx, s3a, s3b, (X15B - 4.0, 10.5, 4.0), (X15B - 3.0, 8.8, 3.6),
         (X15B + 0.8, -0.6, 2.0))
    # "+ FOLLOW" pops in front of the hero bulb (off-center left), at
    # "follow" — visible through the final frames of the video
    _popup(ctx, "C15_Follow", "+ FOLLOW", (X15B - 1.6, -0.9, 3.4), 0.9,
           ctx.word_frame("follow", 16744), s3b, P15["yellow"])
