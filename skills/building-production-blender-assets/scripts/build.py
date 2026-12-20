"""Blender entry point: execute the project's model.py, save, export and inspect a clean import."""
import argparse
import json
from pathlib import Path
import runpy
import sys
import traceback

import bpy


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prepare_export(meshes):
    """Apply rigid modifiers after saving the master; never apply modifiers to a live morph."""
    if not any(o.data.shape_keys or o.find_armature() for o in meshes):
        return True  # The glTF exporter can apply all modifiers itself.
    graph = bpy.context.evaluated_depsgraph_get()
    baked = []
    for obj in meshes:
        if obj.hide_render or not obj.visible_get() or not obj.modifiers:
            continue
        if obj.data.shape_keys or obj.find_armature():
            continue
        # Applying modifiers globally would discard morphs. Only freeze stacks declared static.
        require(obj.get('bake_static_modifiers') is True,
                f'{obj.name}: mixed export would omit rigid modifiers. For a static stack set '
                'obj["bake_static_modifiers"] = True in make(); otherwise adapt the export.')
        require(all(m.show_viewport == m.show_render for m in obj.modifiers),
                f'{obj.name}: match viewport and render modifier visibility before baking.')
        evaluated = obj.evaluated_get(graph)
        baked.append((obj, bpy.data.meshes.new_from_object(
            evaluated, preserve_all_data_layers=True, depsgraph=graph)))
    # Capture all evaluated results before mutating anything in the dependency graph.
    for obj, mesh in baked:
        obj.modifiers.clear()
        obj.data = mesh
    bpy.context.view_layer.update()
    return False


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True, type=Path, help='Fresh package root or one containing only inputs')
    p.add_argument('--params', type=json.loads, default={}, help='JSON object of model parameter overrides')
    require('--' in sys.argv, 'Pass -- --out DIR after --python build/build.py')
    args = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
    require(isinstance(args.params, dict), '--params must be a JSON object.')
    root = args.out.resolve()
    model = Path(__file__).with_name('model.py')
    require(model.is_file(), f'Provide {model} with make(scene, params, root).')
    master = root / 'source/model.blend'
    glb = root / 'delivery/model.glb'
    report = root / 'validation/roundtrip.json'
    for path in (master.parent, glb.parent, report):
        require(not path.exists(), f'{path} exists. Preserve it and choose a fresh --out root.')
    for path in (master.parent, glb.parent):
        path.mkdir(parents=True, exist_ok=False)
    report.parent.mkdir(exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.render.fps = 24  # Default timebase; make() can override it for the receiver.
    scene.frame_start = scene.frame_end = 1  # A longer range opts into one coordinated clip.
    make = runpy.run_path(str(model)).get('make')
    require(callable(make), 'Define make(scene, params, root) in build/model.py.')
    make(scene, args.params, root)
    require(bpy.context.scene == scene, 'Populate the provided scene; do not reset or replace it.')
    require(bpy.context.mode == 'OBJECT', 'Finish make() in Object Mode.')
    scene.frame_set(scene.frame_start)
    meshes = [o for o in scene.objects if o.type == 'MESH']
    require(meshes, 'No mesh surfaces. Convert a delivery copy of any procedural surfaces to meshes.')
    scene.render.filepath = '//renders/model-####'
    require('FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(master), relative_remap=False),
            f'Could not save {master}')
    apply_all = prepare_export(meshes)
    result = bpy.ops.export_scene.gltf(
        filepath=str(glb), export_format='GLB', use_visible=True, use_renderable=True,
        export_apply=apply_all, export_yup=True, export_cameras=False, export_lights=False,
        export_animations=scene.frame_end > scene.frame_start, export_animation_mode='SCENE',
        export_anim_scene_split_object=False, export_skins=True, export_morph=True)
    require('FINISHED' in result and glb.is_file(), f'Export failed: {glb}')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    require('FINISHED' in bpy.ops.import_scene.gltf(filepath=str(glb)), 'Cannot import the exported GLB.')
    imported = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    require(any(len(o.data.polygons) for o in imported), 'GLB has no faces. Check visibility and export flags.')
    data = {'blender': bpy.app.version_string, 'overrides': args.params,
            'export_apply': apply_all, 'imported_meshes': [o.name for o in imported],
            'materials': [m.name for m in bpy.data.materials],
            'actions': [a.name for a in bpy.data.actions]}
    with report.open('x', encoding='utf-8') as out:
        json.dump(data, out, indent=2)
    print(f'Wrote {master}, {glb} and {report}. Inspect the geometry and verify the brief separately.')


try:
    main()
except Exception as error:
    # Surface the failing line of the asset recipe even when called through a Blender operator.
    frames = traceback.extract_tb(error.__traceback__)
    where = next((f for f in reversed(frames) if Path(f.filename).name == 'model.py'), frames[-1])
    raise SystemExit(f'Asset build failed at {where.filename}:{where.lineno} '
                     f'({type(error).__name__}): {error}') from error
