// Run from the package root. Check coverage and retained files, not the truth of observations.
import { readFileSync, realpathSync, statSync } from 'node:fs';
import { extname, relative, sep } from 'node:path';

const mode = process.argv[2];
const required = ['visual', 'rebuild', 'relocation', 'edit', 'receiver'];
const errors = [];
const nonempty = value => typeof value === 'string' && value.trim().length > 0;
const record = value => value !== null && typeof value === 'object' && !Array.isArray(value);

function read(name) {
  const file = `validation/${name}.json`;
  try {
    const data = JSON.parse(readFileSync(file, 'utf8'));
    if (!record(data?.checks)) throw new Error('Expected a checks object keyed by requirement ID.');
    return data;
  } catch (error) {
    throw new Error(`${file}: ${error.message}`);
  }
}

function retained(path, id) {
  // Do not accept a directory, empty redirect or link into a disposable trial as evidence.
  const valid = p => /^(review|validation|source|delivery|build)\//.test(p) &&
    !p.includes('\\') && p.split('/').every(part => part && part !== '.' && part !== '..') &&
    !['validation/requirements.json', 'validation/results.json'].includes(p);
  if (!nonempty(path) || !valid(path) || !extname(path) || /[*?]/.test(path)) {
    errors.push(`${id}: name a retained file including its extension, not ${JSON.stringify(path)}.`);
    return;
  }
  if (mode === 'plan') return;
  try {
    const resolved = relative(realpathSync('.'), realpathSync(path)).split(sep).join('/');
    if (!valid(resolved)) throw new Error('link leaves retained package files');
    const info = statSync(path);
    if (!info.isFile() || !info.size) throw new Error('expected a nonempty file');
  } catch (error) {
    errors.push(`${id}: ${path}: ${error.message}`);
  }
}

function main() {
  if (!['plan', 'verify'].includes(mode)) throw new Error('Usage: node build/check-evidence.mjs plan|verify');
  const { checks } = read('requirements');
  for (const id of required) {
    if (!Object.hasOwn(checks, id)) errors.push(`Missing required check: ${id}`);
  }
  if (!Object.keys(checks).some(id => !required.includes(id))) errors.push('Add checks specific to the brief.');
  for (const [id, check] of Object.entries(checks)) {
    if (!nonempty(id) || !nonempty(check?.test) || !nonempty(check?.expect)) {
      errors.push(`${id}: provide a nonblank ID, test and expect text.`);
    }
    if (!Array.isArray(check?.evidence) || !check.evidence.length) {
      errors.push(`${id}: list at least one evidence file in an array.`);
    } else {
      if (id === 'visual' && !check.evidence.some(p => typeof p === 'string' && /^review\/.+\.png$/i.test(p))) {
        errors.push('visual: cite a rendered PNG under review/, not just its settings or a folder.');
      }
      for (const path of check.evidence) retained(path, id);
    }
  }
  if (mode === 'verify') {
    const results = read('results');
    if (!nonempty(results.replay)) errors.push('Provide the tested rebuild command in results.replay.');
    for (const id of Object.keys(checks)) {
      const result = results.checks[id];
      if (!Object.hasOwn(results.checks, id) || !nonempty(result?.observed)) errors.push(`${id}: missing observation.`);
      if (result?.status !== 'pass') errors.push(`${id}: ${result?.status ?? 'missing status'}; not ready.`);
    }
    for (const id of Object.keys(results.checks)) {
      if (!Object.hasOwn(checks, id)) errors.push(`${id}: result has no matching requirement.`);
    }
    for (const path of ['build/model.py', 'build/build.py', 'source/model.blend', 'delivery/model.glb',
                        'validation/roundtrip.json', 'validation/glb.json']) retained(path, 'package');
  }
  if (errors.length) throw new Error(errors.join('\n'));
  console.log(mode === 'plan' ? 'Check definitions complete. No results tested.' :
    'All checks report pass and files exist. Inspect their contents; this does not certify the asset.');
}

try {
  main();
} catch (error) {
  console.error(`Evidence ${mode ?? 'check'}: ${error.message}`);
  process.exitCode = 1;
}
