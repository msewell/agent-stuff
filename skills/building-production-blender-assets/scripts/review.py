"""Run in a fresh Blender process on an asset-only master. Never save the in-memory staging."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

# Z up, front -Y. The quarter view favors the front but reveals the side and top.
VIEWS = {'front': (0, -1, 0), 'side': (1, 0, 0), 'rear': (0, 1, 0),
         'quarter': (1, -1.6, .9), 'top': (0, 0, 1), 'under': (0, 0, -1)}


def measure(scene, frame):
    scene.frame_set(frame)
    graph = bpy.context.evaluated_depsgraph_get()
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    for inst in graph.object_instances:
        obj = inst.object
        if obj.hide_render or not inst.show_self or obj.type not in {'MESH', 'CURVE', 'SURFACE', 'FONT'}:
            continue
        mesh = obj.to_mesh()
        if mesh is None:
            continue
        try:
            matrix = inst.matrix_world.copy()
            for v in mesh.vertices:
                for i, x in enumerate(matrix @ v.co):
                    if not math.isfinite(x):
                        raise ValueError(f'Non-finite vertex: {obj.name} at frame {frame}')
                    lo[i], hi[i] = min(lo[i], x), max(hi[i], x)
        finally:
            obj.to_mesh_clear()
    if not math.isfinite(lo[0]):
        raise ValueError(f'No visible mesh surface at frame {frame}; check view layer and render flags.')
    return {'frame': frame, 'min': lo, 'max': hi}


def main():
    if not bpy.data.filepath or '--' not in sys.argv:
        raise ValueError('Open the .blend before --python review.py and pass -- OUTPUT_DIR [options].')
    s = bpy.context.scene
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out', type=Path)
    p.add_argument('--views', nargs='+', choices=VIEWS, default=list(VIEWS))
    p.add_argument('--frames', nargs='+', type=int, default=[s.frame_start])
    p.add_argument('--clay', action='store_true')
    framing = p.add_mutually_exclusive_group()
    framing.add_argument('--match', type=Path, help='Reuse center and framing from an earlier review.json')
    framing.add_argument('--detail', type=float, nargs=4, metavar=('X', 'Y', 'Z', 'SPAN'),
                         help='Frame a detail in Blender world coordinates with a square view of width SPAN.')
    p.add_argument('--relight', action='store_true', help='Move the studio key to the opposite side.')
    # Low-cost review settings; not final presentation quality.
    p.add_argument('--pixels', type=int, default=480)
    p.add_argument('--samples', type=int, default=4)
    a = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if a.out.exists():
        raise ValueError(f'{a.out} exists; choose a fresh review directory.')
    if a.pixels < 1 or a.samples < 1:
        raise ValueError('Pixels and samples must be positive.')
    for frame in a.frames:
        if not s.frame_start <= frame <= s.frame_end:
            raise ValueError(f'Frame {frame} outside scene range {s.frame_start}–{s.frame_end}. '
                             'Choose an authored frame or fix the scene range in make().')
    bounds = [measure(s, f) for f in dict.fromkeys(a.frames)]
    lo = Vector(min(b['min'][i] for b in bounds) for i in range(3))
    hi = Vector(max(b['max'][i] for b in bounds) for i in range(3))
    # A square view spanning the bounding diagonal plus 10% fits every angle and pose.
    diagonal = (hi - lo).length
    center, span = (lo + hi) / 2, diagonal * 1.1
    if a.detail:
        center, span = Vector(a.detail[:3]), a.detail[3]
    if a.match:
        try:
            prev = json.loads(a.match.read_text(encoding='utf-8'))
            center, span = Vector(prev['center']), float(prev['span'])
        except (OSError, KeyError, TypeError, ValueError, OverflowError) as error:
            raise ValueError(f'Invalid --match {a.match}: expected review.json with a 3D center '
                             f'and positive span ({error}).') from error
    if len(center) != 3 or not all(map(math.isfinite, center)) or not math.isfinite(span) or span <= 0:
        raise ValueError('Empty extent or invalid framing. Inspect geometry and --match input.')
    a.out.mkdir(parents=True, exist_ok=False)
    report = {'center': list(center), 'span': span, 'bounds': bounds, 'units': 'Blender units',
              'frames': a.frames, 'views': a.views, 'clay': a.clay, 'relight': a.relight}
    for ob in s.objects:
        if ob.type == 'LIGHT':
            ob.hide_render = True
    s.world = bpy.data.worlds.new('Neutral studio')
    s.world.color = (.32, .32, .32)  # Neutral fill for unlit sides.
    s.render.engine = 'CYCLES'
    s.cycles.device, s.cycles.samples = 'CPU', a.samples
    s.render.resolution_x = s.render.resolution_y = a.pixels
    s.render.resolution_percentage = 100
    s.render.pixel_aspect_x = s.render.pixel_aspect_y = 1
    s.render.use_border = s.render.use_compositing = s.render.use_sequencer = False
    s.render.film_transparent = False
    s.render.image_settings.file_format = 'PNG'
    if a.clay:
        bpy.context.view_layer.material_override = bpy.data.materials.new('Clay')
    camera = bpy.data.cameras.new('Review')
    cam = bpy.data.objects.new('Review', camera)
    s.collection.objects.link(cam)
    camera.type, camera.ortho_scale = 'ORTHO', span
    # Keep the camera and lights outside the full model even for a tight detail crop.
    distance = max(diagonal, span)
    # Center the subject at three scene extents and leave equal depth behind it.
    camera_distance = 3 * distance
    camera.clip_start, camera.clip_end = distance / 100, 2 * camera_distance
    # Studio powers in watts at unit scale: 90 W key for shape, softer 55 W rim for separation.
    side = -1 if a.relight else 1
    for direction, power in [((-side, -1, 2), 90), ((side, 1, 1), 55)]:
        light = bpy.data.lights.new('Softbox', 'AREA')
        light.size, light.energy = distance, power * distance**2  # inverse-square falloff
        lamp = bpy.data.objects.new('Softbox', light)
        s.collection.objects.link(lamp)
        lamp.location = center + Vector(direction) * distance
        lamp.rotation_euler = (center - lamp.location).to_track_quat('-Z', 'Y').to_euler()
    for b in bounds:
        s.frame_set(b['frame'])
        s.camera = cam
        for view in dict.fromkeys(a.views):
            axis = Vector(VIEWS[view]).normalized()
            cam.location = center + axis * camera_distance
            cam.rotation_euler = (-axis).to_track_quat('-Z', 'Y').to_euler()
            path = a.out / f"{view}-{b['frame']}.png"
            s.render.filepath = str(path.resolve())
            if 'FINISHED' not in bpy.ops.render.render(write_still=True) or not path.is_file():
                raise RuntimeError(f'Render failed for {path}; inspect the Blender log.')
    # A partial render must not leave a completion report.
    (a.out / 'review.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(f'Review written to {a.out}. Inspect the PNGs; bounds alone do not verify appearance.')


try:
    main()
except Exception as error:
    raise SystemExit(f'Blender review: {error}') from error
