# common.py — shared Blender helpers for the GeosFact's long explainer builds.
# Extracted VERBATIM (adapted only for parameters) from
# blender-051-explainer/scene_explainer.py (proven: 050 + 051 shipped).
# Imported by scene_long010.py AND by the chapter set modules.
# Runs INSIDE Blender (bpy). Chapter modules use `import common as C`
# plus the ctx namespace the main scene file passes to build(ctx).
import bpy
import math
from mathutils import Vector, Matrix


def sec_to_frame(s, total):
    return max(1, min(total, int(round(s * 30)) + 1))


def word_frame(word, default, words, total):
    for w, s, e in words:
        if w.strip().lower() == word:
            return sec_to_frame(s, total)
    return default


def mat(name, rgb, rough=0.85, emit=None, emit_strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emit is not None:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    return m


def box(name, loc, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o


def rbox(name, loc, dims, material, bevel=0.09):
    o = box(name, loc, (dims[0] / 2, dims[1] / 2, dims[2] / 2), material)
    mod = o.modifiers.new("round", "BEVEL")
    mod.width = bevel
    mod.segments = 3
    return o


def sphere(name, loc, scale, material, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, segments=seg, ring_count=16)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o


def cylinder(name, loc, rot, radius, depth, material):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, rotation=rot, radius=radius, depth=depth)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o


def capsule(name, loc, rot, radius, length, material):
    try:
        bpy.ops.mesh.primitive_capsule_add(location=loc, rotation=rot, radius=radius, depth=length)
        o = bpy.context.active_object
        o.name = name
        o.data.materials.append(material)
        return o
    except Exception:
        return cylinder(name, loc, rot, radius, length, material)


def torus(name, loc, material, major=0.17, minor=0.032):
    bpy.ops.mesh.primitive_torus_add(location=loc, major_radius=major, minor_radius=minor)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o


def cone(name, loc, rot, radius, depth, material):
    bpy.ops.mesh.primitive_cone_add(location=loc, rotation=rot, radius1=radius, radius2=0.0, depth=depth)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o


def text_popup(name, body, loc, material, size=1.0):
    bpy.ops.object.text_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.body = body
    o.data.size = size
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    o.data.materials.append(material)
    return o


def sun_light(name, loc, rot, energy):
    bpy.ops.object.light_add(type="SUN", location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.energy = energy
    o.rotation_euler = rot
    return o


def point_light(name, loc, energy, color=(1.0, 1.0, 1.0), radius=1.0):
    bpy.ops.object.light_add(type="POINT", location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.energy = energy
    o.data.color = color
    o.data.shadow_soft_size = radius
    return o


def parent_to(obj, parent):
    bpy.context.view_layer.update()
    obj.parent = parent
    obj.matrix_parent_inverse = parent.matrix_world.inverted()


def key(obj, path, frame, value):
    if path == "location":
        obj.location = value
    elif path == "rotation_euler":
        obj.rotation_euler = value
    elif path == "scale":
        obj.scale = value
    obj.keyframe_insert(data_path=path, frame=frame)


# ---- palette (051 proven) ----
M_WALL = mat("Wall", (0.16, 0.18, 0.35))
M_FLOOR = mat("Floor", (0.30, 0.22, 0.16))
M_BEDFRAME = mat("BedFrame", (0.35, 0.22, 0.12))
M_MATTRESS = mat("Mattress", (0.92, 0.90, 0.85))
M_PILLOW = mat("Pillow", (0.95, 0.95, 0.97))
M_BLANKET = mat("Blanket", (0.75, 0.45, 0.55))
M_MOON = mat("Moon", (0.98, 0.95, 0.75), 1.0, emit=(0.98, 0.95, 0.75), emit_strength=1.2)
M_STAR = mat("Star", (1.0, 1.0, 1.0), 1.0, emit=(1.0, 1.0, 1.0), emit_strength=2.0)
M_WHITE = mat("White", (0.98, 0.98, 0.98), 0.55)
M_BLACK = mat("Black", (0.05, 0.05, 0.05), 0.4)
M_YELLOW = mat("Yellow", (1.0, 0.84, 0.22), 0.6, emit=(1.0, 0.72, 0.08), emit_strength=0.35)
M_BLUE = mat("BluePocket", (0.25, 0.65, 0.95), 0.6)
M_GREY = mat("Grey", (0.22, 0.22, 0.25), 0.7)
M_GOLD = mat("Gold", (1.0, 0.75, 0.2), 0.4, emit=(1.0, 0.7, 0.15), emit_strength=1.5)
M_FLESH = mat("Flesh", (0.85, 0.45, 0.40), 0.7)
M_FLESH_DARK = mat("FleshDark", (0.60, 0.25, 0.28), 0.8)
M_FLESH_PALE = mat("FleshPale", (0.93, 0.62, 0.55), 0.7)
M_TURB = mat("Turbinate", (0.92, 0.38, 0.38), 0.6)
M_TURB_DARK = mat("TurbinateDark", (0.78, 0.22, 0.25), 0.6)
M_BLOOD = mat("Blood", (0.75, 0.08, 0.10), 0.5, emit=(0.6, 0.05, 0.08), emit_strength=0.6)
M_ARROW = mat("Arrow", (0.30, 0.65, 1.0), 0.5, emit=(0.25, 0.55, 1.0), emit_strength=1.0)
M_ARROW_UP = mat("ArrowUp", (0.85, 0.10, 0.08), 0.5, emit=(0.7, 0.05, 0.05), emit_strength=0.8)
M_AIR = mat("Air", (0.95, 0.98, 1.0), 0.9, emit=(0.9, 0.95, 1.0), emit_strength=0.5)
M_PLUG = mat("Plug", (0.15, 0.10, 0.12), 0.6)
M_TISSUE = mat("Tissue", (0.95, 0.95, 0.95), 0.9)
M_LAMP = mat("Lamp", (1.0, 0.75, 0.35), 0.8, emit=(1.0, 0.7, 0.3), emit_strength=1.5)
M_BOOK_R = mat("BookR", (0.75, 0.25, 0.25), 0.7)
M_BOOK_G = mat("BookG", (0.25, 0.55, 0.30), 0.7)
M_BOOK_B = mat("BookB", (0.20, 0.40, 0.75), 0.7)
M_BOOK_Y = mat("BookY", (0.95, 0.75, 0.20), 0.7)
M_FRAME = mat("Frame", (0.55, 0.38, 0.20), 0.6)
M_PIC = mat("Pic", (0.55, 0.75, 0.85), 0.8)
M_ROSE = mat("Rose", (0.72, 0.42, 0.48), 0.85)
# extras for the long chapters (define your own via mat() if you need more)
M_GREEN = mat("Green", (0.25, 0.65, 0.35), 0.7)
M_ORANGE = mat("Orange", (0.95, 0.55, 0.15), 0.7)
M_PURPLE = mat("Purple", (0.55, 0.35, 0.75), 0.7)
M_CYAN = mat("Cyan", (0.25, 0.75, 0.85), 0.6)
M_DARKBLUE = mat("DarkBlue", (0.12, 0.18, 0.45), 0.8)
M_PAPER = mat("Paper", (0.96, 0.94, 0.88), 0.9)
M_SCREEN = mat("Screen", (0.10, 0.35, 0.55), 0.5, emit=(0.10, 0.30, 0.50), emit_strength=0.8)
M_WOOD = mat("Wood", (0.45, 0.30, 0.18), 0.8)


# ================= NERD BUILDER (matches character-ref.jpg; 051 proven) =================
def make_nerd(tag, loc):
    bpy.ops.object.empty_add(location=loc)
    root = bpy.context.active_object
    root.name = f"Nerd{tag}Root"
    legL = capsule(f"Nerd{tag}LegL", (loc[0] - 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legL, root)
    legR = capsule(f"Nerd{tag}LegR", (loc[0] + 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legR, root)
    body = rbox(f"Nerd{tag}Body", (loc[0], loc[1], 1.45), (0.95, 0.60, 1.10), M_YELLOW, bevel=0.18)
    parent_to(body, root)
    pocket = rbox(f"Nerd{tag}Pocket", (loc[0], loc[1] + 0.31, 1.35), (0.30, 0.06, 0.28), M_BLUE, bevel=0.03)
    parent_to(pocket, root)
    armL = capsule(f"Nerd{tag}ArmL", (loc[0] - 0.60, loc[1], 1.45), (0, 0, math.radians(12)), 0.14, 0.62, M_GREY)
    parent_to(armL, root)
    armR = capsule(f"Nerd{tag}ArmR", (loc[0] + 0.60, loc[1], 1.45), (0, 0, math.radians(-12)), 0.14, 0.62, M_GREY)
    parent_to(armR, root)
    HEAD_C = Vector((loc[0], loc[1], 2.62))
    head = sphere(f"Nerd{tag}Head", HEAD_C, (0.62, 0.58, 0.62), M_WHITE, seg=32)
    for p in head.data.polygons:
        p.use_smooth = True
    parent_to(head, root)
    bpy.context.view_layer.update()
    R = Matrix.Rotation(0.0, 4, "X")

    def hl2w(lx, ly, lz):
        return HEAD_C + R @ Vector((lx, ly, lz))

    def hnorm(lx, ly, lz):
        a, b, c = 0.62, 0.58, 0.62
        n_local = Vector((lx / (a * a), ly / (b * b), lz / (c * c))).normalized()
        return (R @ n_local).normalized()

    def parent_feature(obj):
        bpy.context.view_layer.update()
        obj.parent = head
        obj.matrix_parent_inverse = head.matrix_world.inverted()

    for sx in (-1, 1):
        e = sphere(f"Nerd{tag}Eye{'L' if sx < 0 else 'R'}",
                   hl2w(sx * 0.19, 0.56, 0.10), (0.055, 0.055, 0.055), M_BLACK, seg=12)
        parent_feature(e)
    for sx in (-1, 1):
        gloc = hl2w(sx * 0.21, 0.55, 0.10)
        g = torus(f"Nerd{tag}Glass{'L' if sx < 0 else 'R'}", gloc, M_BLACK, major=0.17, minor=0.032)
        g.rotation_mode = "QUATERNION"
        g.rotation_quaternion = hnorm(sx * 0.21, 0.55, 0.10).to_track_quat("Z", "Y")
        parent_feature(g)
    bridge = cylinder(f"Nerd{tag}GlassBridge", hl2w(0, 0.55, 0.10),
                      (0, math.radians(90), 0), 0.025, 0.16, M_BLACK)
    parent_feature(bridge)
    MOUTH_BASE = (0.06, 0.04, 0.05)
    mouth = sphere(f"Nerd{tag}Mouth", hl2w(0, 0.56, -0.20), MOUTH_BASE, M_BLACK, seg=12)
    parent_feature(mouth)
    return {"root": root, "head": head, "mouth": mouth, "armL": armL, "armR": armR,
            "body": body, "legL": legL, "legR": legR, "mouth_base": MOUTH_BASE,
            "head_c": HEAD_C}


def lip_sync(nerd, f_start, f_end, words, total):
    base = nerd["mouth_base"]
    open_s = (base[0] * 1.7, base[1] * 1.7, base[2] * 1.7)
    mouth = nerd["mouth"]
    intervals = []
    for w, s, e in words:
        fs, fe = sec_to_frame(s, total), sec_to_frame(e, total)
        if fe < f_start or fs > f_end:
            continue
        intervals.append((max(fs, f_start), min(fe, f_end)))
    if not intervals:
        return
    mouth.scale = base
    mouth.keyframe_insert(data_path="scale", frame=f_start)
    for fs, fe in intervals:
        mouth.scale = open_s
        mouth.keyframe_insert(data_path="scale", frame=fs)
        mouth.scale = base
        mouth.keyframe_insert(data_path="scale", frame=fe)
    mouth.scale = base
    mouth.keyframe_insert(data_path="scale", frame=f_end)


def park(nerd, frame, x):
    """Hide a nerd outside its shots: far behind the camera + scale ~0."""
    key(nerd["root"], "location", frame, (x, 50, -10))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (0.001, 0.001, 0.001))


def place_standing(nerd, frame, x, y, z=0.0):
    key(nerd["root"], "location", frame, (x, y, z))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))


def place_lying(nerd, frame, x, y, z=0.95):
    key(nerd["root"], "location", frame, (x, y, z))
    key(nerd["root"], "rotation_euler", frame, (math.radians(90), 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))


def place_sitting(nerd, frame, x, y, z=0.75):
    key(nerd["root"], "location", frame, (x, y, z))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))


def pop_scale(obj, f_in, f_out, peak=1.0):
    key(obj, "scale", f_in - 1, (0.001, 0.001, 0.001))
    key(obj, "scale", f_in, (peak * 1.25, peak * 1.25, peak * 1.25))
    key(obj, "scale", f_in + 6, (peak, peak, peak))
    key(obj, "scale", f_out - 1, (peak, peak, peak))
    key(obj, "scale", f_out, (0.001, 0.001, 0.001))


# ================= CAMERA =================
def aim_cam(loc, target):
    aim = Vector(target) - Vector(loc)
    return aim.to_track_quat("-Z", "Y").to_euler()


def action_fcurves(obj):
    anim = obj.animation_data
    if anim is None or anim.action is None:
        return []
    action = anim.action
    if hasattr(action, "fcurves"):
        try:
            return list(action.fcurves)
        except Exception:
            pass
    fcs = []
    slot = getattr(anim, "action_slot", None)
    for layer in getattr(action, "layers", []):
        for strip in getattr(layer, "strips", []):
            cb = getattr(strip, "channelbag", None)
            if cb is None:
                continue
            try:
                bag = cb(slot) if callable(cb) else cb
            except Exception:
                continue
            if bag is not None:
                fcs.extend(bag.fcurves)
    return fcs


def cam_key(cam, frame, loc, target, interp="LINEAR"):
    cam.location = loc
    cam.rotation_euler = aim_cam(loc, target)
    cam.keyframe_insert(data_path="location", frame=frame)
    cam.keyframe_insert(data_path="rotation_euler", frame=frame)
    for fc in action_fcurves(cam):
        if fc.data_path in ("location", "rotation_euler"):
            for kp in fc.keyframe_points:
                if kp.co.x == frame:
                    kp.interpolation = interp


def setup_render(scene, resw, resh, total):
    try:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = resw
    scene.render.resolution_y = resh
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 90
    scene.render.film_transparent = False
    scene.frame_start = 1
    scene.frame_end = total
    try:
        scene.eevee.use_soft_shadows = True
        # QC parent 2 Des 21:41 WIB: grain/noise BERAT di stills ch01-05
        # (32 samples). Naik ke 64. Biaya: wall render naik ~30-40%.
        scene.eevee.taa_render_samples = 64
    except Exception:
        pass
    # Compositor denoise — Blender 5.0 Eevee TIDAK PUNYA scene.eevee.use_denoise
    # (terverifikasi 2 Des 2026: hasattr == False; try/except lama diam-diam
    # tidak melakukan apa-apa). Denoise adanya di compositor: Render Layers ->
    # Denoise (OpenImageDenoise) -> Composite. Berlaku untuk tiap frame yang
    # di-render dengan write_still, headless included.
    try:
        scene.use_nodes = True
        tree = scene.node_tree
        rl = tree.nodes.get("Render Layers")
        if rl is None:
            rl = tree.nodes.new("CompositorNodeRLayers")
        comp = tree.nodes.get("Composite")
        if comp is None:
            comp = tree.nodes.new("CompositorNodeComposite")
        den = tree.nodes.get("Denoise")
        if den is None:
            den = tree.nodes.new("CompositorNodeDenoise")
        for link in list(tree.links):
            if link.to_node == comp:
                tree.links.remove(link)
        tree.links.new(rl.outputs["Image"], den.inputs["Image"])
        tree.links.new(den.outputs["Image"], comp.inputs["Image"])
    except Exception as _e:
        print(f"BLENDER_LONG010: compositor denoise setup failed: {_e}")


def world_setup(scene, rgb=(0.05, 0.06, 0.14)):
    world = bpy.data.worlds.new("Night")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*rgb, 1.0)
    bg.inputs[1].default_value = 1.0
    scene.world = world
