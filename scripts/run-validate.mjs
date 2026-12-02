#!/usr/bin/env node
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const validators = [
  'scripts/validate_library.py',
  'scripts/validate_qml_module.py',
  'scripts/validate_qec_module.py',
  'scripts/validate_qkd_module.py',
  'scripts/validate_qha_module.py',
  'scripts/validate_cc_module.py',
  'scripts/validate_mlt_module.py',
  'scripts/validate_de_module.py',
  'scripts/validate_ss_module.py',
  'scripts/validate_dgv_module.py',
  'scripts/validate_econ_module.py',
  'scripts/validate_fin_module.py',
  'scripts/validate_phy_module.py',
  'scripts/validate_bio_module.py',
  'scripts/validate_chem_module.py',
  'scripts/validate_documented_operations.py',
  'scripts/validate_ml_gpu_module.py',
  'scripts/validate_agent_security_module.py',
  'scripts/validate_journal_writing_module.py',
  'scripts/validate_peer_review_module.py',
  'scripts/validate_photonics_module.py',
];

function findPython() {
  for (const cmd of process.platform === 'win32' ? ['python', 'python3'] : ['python3', 'python']) {
    const check = spawnSync(cmd, ['--version'], { stdio: 'ignore' });
    if (check.status === 0) return cmd;
  }
  throw new Error('Python 3.10+ is required to run validation scripts.');
}

const py = findPython();
for (const script of validators) {
  const res = spawnSync(py, [path.join(root, script)], {
    cwd: root,
    stdio: 'inherit',
    env: { ...process.env, PYTHONUTF8: '1', PYTHONIOENCODING: 'utf-8' },
  });
  if (res.status !== 0) process.exit(res.status ?? 1);
}
