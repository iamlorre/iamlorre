"""Camera helpers for Blender AI Film.

Paste this whole file into one Blender Python call, then use the functions in later calls
through bpy.app.driver_namespace['BAF'] (they are stored there so they survive between calls).

Everything works on one scene (use_scene) with one camera that tracks an empty.
Positions are world coordinates in metres; frames are scene frames.
"""
import os
import random

import bpy

_S = {"scene": None, "cam": "BAF_CAM", "tgt": "BAF_TARGET"}


def use_scene(scene=None, cam="BAF_CAM", tgt="BAF_TARGET"):
    """Choose the scene to work in and make sure the camera rig exists."""
    sc = scene or bpy.context.scene
    _S.update(scene=sc, cam=cam, tgt=tgt)
    D = bpy.data.objects
    if tgt not in D:
        e = bpy.data.objects.new(tgt, None)
        sc.collection.objects.link(e)
    if cam not in D:
        c = bpy.data.objects.new(cam, bpy.data.cameras.new(cam))
        sc.collection.objects.link(c)
    c, e = D[cam], D[tgt]
    if not any(k.type == "TRACK_TO" for k in c.constraints):
        k = c.constraints.new("TRACK_TO")
        k.target = e
        k.track_axis = "TRACK_NEGATIVE_Z"
        k.up_axis = "UP_Y"
    sc.camera = c
    return c, e


def fcurves(idb):
    """All f-curves of an object or datablock (Blender 5 layered actions and older actions)."""
    ad = getattr(idb, "animation_data", None)
    if not ad or not ad.action:
        return []
    act, out = ad.action, []
    layers = getattr(act, "layers", None)
    if layers is not None and len(layers):
        for layer in layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    out += list(bag.fcurves)
    elif hasattr(act, "fcurves"):
        out = list(act.fcurves)
    return out


def clear_keys(obj, f0, f1, path=None):
    """Remove keys between two frames (inclusive), optionally for one data path only."""
    for fc in fcurves(obj):
        if path and fc.data_path != path:
            continue
        idx = [i for i, k in enumerate(fc.keyframe_points) if f0 <= k.co[0] <= f1]
        for i in reversed(idx):
            fc.keyframe_points.remove(fc.keyframe_points[i])
        fc.update()


def _rig():
    D = bpy.data.objects
    return D[_S["cam"]], D[_S["tgt"]]


def key_cam(frame, cam_pos, aim_pos, lens=None):
    """Key the camera position, the point it looks at and (optionally) the lens in mm."""
    c, t = _rig()
    c.location = cam_pos
    c.keyframe_insert("location", frame=frame)
    t.location = aim_pos
    t.keyframe_insert("location", frame=frame)
    if lens:
        c.data.lens = lens
        c.data.keyframe_insert("lens", frame=frame)


def take(f0, f1, waypoints):
    """One continuous camera move. waypoints = [(frame, cam_pos, aim_pos[, lens]), ...]."""
    c, t = _rig()
    clear_keys(c, f0, f1, "location")
    clear_keys(t, f0, f1, "location")
    clear_keys(c.data, f0, f1, "lens")
    for w in waypoints:
        key_cam(w[0], w[1], w[2], w[3] if len(w) > 3 else None)
    linear()


def _position(obj, frame):
    """World position of an object at a frame, also when the scene is not the one on screen."""
    sc = _S["scene"]
    layer = sc.view_layers[0]
    layer.update()          # make sure this scene has an evaluated copy to read from
    sc.frame_set(frame)     # then move to the frame so the animation is evaluated in it
    return obj.evaluated_get(layer.depsgraph).matrix_world.translation.copy()


def follow(obj_name, f0, f1, waypoints, step=6):
    """Camera that rides with a moving object (a car, a lift).

    waypoints = [(frame, cam_offset, aim_offset, lens), ...] where the offsets are measured
    from the object's position. The object's rotation is not applied to the offsets.
    """
    sc = _S["scene"]
    obj = bpy.data.objects[obj_name]
    c, t = _rig()
    clear_keys(c, f0, f1, "location")
    clear_keys(t, f0, f1, "location")
    clear_keys(c.data, f0, f1, "lens")
    frames = sorted(set(list(range(f0, f1 + 1, step)) + [f1] + [w[0] for w in waypoints]))
    keep = sc.frame_current
    for f in frames:
        for a, b in zip(waypoints, waypoints[1:]):
            if a[0] <= f <= b[0]:
                u = (f - a[0]) / max(1, b[0] - a[0])
                p = _position(obj, f)
                off = [a[1][i] + (b[1][i] - a[1][i]) * u for i in range(3)]
                aim = [a[2][i] + (b[2][i] - a[2][i]) * u for i in range(3)]
                lens = a[3] + (b[3] - a[3]) * u
                key_cam(f, (p.x + off[0], p.y + off[1], p.z + off[2]),
                        (p.x + aim[0], p.y + aim[1], p.z + aim[2]), lens)
                break
    sc.frame_set(keep)
    linear()


def shake(f0, f1, amp=0.01, step=3, seed=1, aim_amp=None):
    """Add small handheld noise between two frames. amp is in metres."""
    rnd = random.Random(seed)
    c, t = _rig()
    for obj, a in ((c, amp), (t, amp if aim_amp is None else aim_amp)):
        for fc in [x for x in fcurves(obj) if x.data_path == "location"]:
            vals = [(f, fc.evaluate(f) + rnd.uniform(-a, a)) for f in range(f0 + 1, f1, step)]
            for f, v in vals:
                fc.keyframe_points.insert(f, v, options={"FAST"})
            fc.update()
    linear()


def linear():
    """Make every key linear so nothing drifts between keys. Constant keys are left alone."""
    sc = _S["scene"]
    n = 0
    blocks = list(sc.objects) + [o.data for o in sc.objects if o.type == "CAMERA"]
    for idb in blocks:
        for fc in fcurves(idb):
            for kp in fc.keyframe_points:
                if kp.interpolation not in ("LINEAR", "CONSTANT"):
                    kp.interpolation = "LINEAR"
                    n += 1
    return n


def _grey(sc, size):
    r = sc.render
    r.engine = "BLENDER_WORKBENCH"
    sc.display.shading.color_type = "OBJECT"
    r.resolution_x, r.resolution_y = size
    r.resolution_percentage = 100
    r.use_stamp = False
    return r


def _still_format(r, quality=90):
    try:
        r.image_settings.media_type = "IMAGE"
    except (AttributeError, TypeError):
        pass
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = quality


def check_stills(frames, outdir, size=(480, 270)):
    """Render small stills along a take so they can be viewed together before exporting."""
    sc = _S["scene"]
    os.makedirs(outdir, exist_ok=True)
    r = _grey(sc, size)
    _still_format(r, 80)
    keep = sc.frame_current
    for f in frames:
        sc.frame_set(f)
        r.filepath = os.path.join(outdir, "f%05d.jpg" % f)
        bpy.ops.render.render(write_still=True, scene=sc.name)
    sc.frame_set(keep)
    return len(frames)


def export_still(frame, path, size=(1280, 720)):
    """Layout still for a location picture."""
    sc = _S["scene"]
    r = _grey(sc, size)
    _still_format(r, 92)
    keep = sc.frame_current
    sc.frame_set(frame)
    r.filepath = path
    bpy.ops.render.render(write_still=True, scene=sc.name)
    sc.frame_set(keep)
    return path


def export_video(f0, f1, path, size=(1280, 720)):
    """Grey H.264 video of a frame range, no labels. Width and height must be even."""
    sc = _S["scene"]
    r = _grey(sc, size)
    try:
        r.image_settings.media_type = "VIDEO"
    except (AttributeError, TypeError):
        pass
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "MPEG4"
    r.ffmpeg.codec = "H264"
    r.ffmpeg.constant_rate_factor = "HIGH"
    r.ffmpeg.audio_codec = "NONE"
    keep = (sc.frame_start, sc.frame_end)
    sc.frame_start, sc.frame_end = f0, f1
    r.filepath = path
    bpy.ops.render.render(animation=True, scene=sc.name)
    sc.frame_start, sc.frame_end = keep
    return {"path": path, "bytes": os.path.getsize(path), "seconds": (f1 - f0 + 1) / sc.render.fps}


bpy.app.driver_namespace["BAF"] = dict(
    use_scene=use_scene, fcurves=fcurves, clear_keys=clear_keys, key_cam=key_cam, take=take,
    follow=follow, shake=shake, linear=linear, check_stills=check_stills,
    export_still=export_still, export_video=export_video)
result = {"ok": sorted(bpy.app.driver_namespace["BAF"].keys())}
