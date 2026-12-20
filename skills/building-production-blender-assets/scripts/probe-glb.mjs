// Local, self-contained GLB files only. Measure evaluated triangle surfaces, not accessors' min/max.
import { readFileSync } from 'node:fs';
// Copy this script into the project before running so ESM finds the project's dependencies.
const [file, ...times] = process.argv.slice(2);
const requireThat = (ok, message) => { if (!ok) throw new Error(message); };

async function main() {
  requireThat(file, 'Usage: node probe-glb.mjs FILE.glb [CLIP_INDEX:SECONDS ...]');
  const bytes = readFileSync(file);
  requireThat(bytes.toString('ascii', 0, 4) === 'glTF', 'Expected a binary glTF (.glb), not JSON.');
  const { default: validator } = await import('gltf-validator');
  const { issues } = await validator.validateBytes(bytes);
  const { numErrors, numWarnings, messages, truncated } = issues;
  // Show the first five errors, not unrelated warnings that precede them.
  const errors = messages.filter(message => message.severity === 0);
  requireThat(!numErrors, `Invalid GLB (${numErrors} errors): ${JSON.stringify(errors.slice(0, 5))}`);
  // In GLB 2.0 the first chunk follows the 12-byte header and an 8-byte chunk header.
  const doc = JSON.parse(bytes.toString('utf8', 20, 20 + bytes.readUInt32LE(12)));
  for (const resource of [...(doc.buffers ?? []), ...(doc.images ?? [])]) {
    requireThat(!('uri' in resource), 'Embed buffers and images as buffer views before probing.');
  }
  requireThat(!doc.extensionsUsed?.includes('EXT_mesh_gpu_instancing'),
    'Realize instances on a delivery copy or measure each instance in the target runtime.');
  const { AnimationMixer, LoopOnce, Vector3, Box3 } = await import('three');
  const { GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js');
  const loader = new GLTFLoader();
  // Node has no browser image pipeline. Leave embedded textures in the validated file but skip decoding.
  loader.register(() => ({ name: 'GeometryOnly', loadTexture: async () => null }));
  const { scene, animations } = await loader.parseAsync(
    bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), '');
  const meshes = [];
  scene.traverseVisible(o => {
    requireThat(!o.isPoints && !o.isLine, 'Use triangle surfaces; point and line primitives are not measured.');
    if (o.isMesh) meshes.push(o);
  });
  requireThat(meshes.length, 'Default scene has no visible triangle meshes. Check export selection.');
  const parts = meshes.map(o => ({
    name: o.name, parent: o.parent?.name, material: o.material.name,
    triangles: (o.geometry.index ?? o.geometry.attributes.position).count / 3,
    morphs: o.morphTargetDictionary, joints: o.skeleton?.bones.map(b => b.name)
  }));
  function measure() {
    scene.updateMatrixWorld(true);
    const all = new Box3(), point = new Vector3();
    const bounds = meshes.map(o => {
      o.skeleton?.update();
      const box = new Box3();
      // Indexed primitives can share a position buffer. Unused vertices do not belong to this part.
      const { index, attributes } = o.geometry;
      const count = index?.count ?? attributes.position.count;
      for (let i = 0; i < count; i++) {
        o.getVertexPosition(index ? index.getX(i) : i, point).applyMatrix4(o.matrixWorld);
        box.expandByPoint(point);
      }
      requireThat(!box.isEmpty() && [...box.min, ...box.max].every(Number.isFinite),
        `Invalid evaluated bounds on ${o.name}`);
      all.union(box);
      return { min: box.min.toArray(), max: box.max.toArray(), weights: o.morphTargetInfluences?.slice() };
    });
    return { size: all.getSize(point).toArray(), bounds };
  }
  const rest = measure();
  const clips = animations.map(clip => ({ name: clip.name, end: clip.duration,
    start: Math.min(...clip.tracks.map(t => t.times[0])), tracks: clip.tracks.map(t => t.name) }));
  const samples = [];
  for (const item of times) {
    const match = /^(\d+):(\d+(?:\.\d+)?)$/.exec(item);
    requireThat(match, `Expected zero-based clip index and seconds, e.g. 0:0.5; got ${item}`);
    const index = Number(match[1]), seconds = Number(match[2]);
    const clip = animations[index];
    requireThat(clip, `Unknown clip ${index}; run without times to list available clips.`);
    const { start, end } = clips[index];
    requireThat(seconds >= start && seconds <= end,
      `Sample ${item} outside authored range ${start}–${end} seconds; use reported sampler times.`);
    const mixer = new AnimationMixer(scene);
    const action = mixer.clipAction(clip);
    action.setLoop(LoopOnce, 1);
    action.clampWhenFinished = true;
    action.play();
    mixer.setTime(seconds);
    samples.push({ index, seconds, ...measure() });
    mixer.stopAllAction();
    mixer.uncacheRoot(scene);
  }
  console.log(JSON.stringify({ file, units: 'meters, Y up', imagesDecoded: false,
    issues: { numErrors, numWarnings, messages, truncated }, parts, clips, rest, samples }));
}

main().catch(error => {
  console.error(`GLB probe: ${file ?? ''}: ${error.message}`);
  if (error.code === 'ERR_MODULE_NOT_FOUND') console.error('Copy the probe into the build folder. Check project dependencies: three@0.187.0 and gltf-validator@2.0.0-dev.3.10.');
  process.exitCode = 1;
});
