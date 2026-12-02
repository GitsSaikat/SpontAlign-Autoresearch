import test from 'node:test';
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { readCatalog, readComponents, resolveSkills, resolveComponents, recommendComponents, operate } from '../packages/spontalign-autoresearch/src/index.js';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const catalog=readCatalog(root);
const one=resolveSkills(catalog,['autoresearch']);
function temporary(t) {
  const dir=fs.mkdtempSync(path.join(fs.realpathSync(os.tmpdir()),'sa-test-'));
  t.after(()=>fs.rmSync(dir,{recursive:true,force:true}));return dir;
}
test('every seed name and old path resolve to the documented renamed skill',()=>{
  const migration=JSON.parse(fs.readFileSync(path.join(root,'migration.json'),'utf8'));
  for(const m of migration.mappings) for(const selector of [m.old_name,m.old_path])
    assert.equal(resolveSkills(catalog,[selector])[0].name,m.new_name);
  assert.throws(()=>resolveSkills(catalog,['nonexistent']),/Unknown skill/);
});
test('dry run validates source but creates no destination',t=>{
  const dir=temporary(t),target=path.join(dir,'missing');
  assert.equal(operate('install',one,target,{dryRun:true}).dry_run,true);
  assert.equal(fs.existsSync(target),false);
});
test('install, idempotent update, and uninstall preserve unrelated files',t=>{
  const dir=temporary(t);fs.writeFileSync(path.join(dir,'personal.txt'),'keep');
  operate('install',one,dir);const dest=path.join(dir,one[0].name,'SKILL.md');
  assert.match(fs.readFileSync(dest,'utf8'),/sa-lead-research/);
  operate('update',one,dir);operate('uninstall',one,dir);
  assert.equal(fs.existsSync(dest),false);assert.equal(fs.readFileSync(path.join(dir,'personal.txt'),'utf8'),'keep');
});
test('locally modified files block both update and uninstall without data loss',t=>{
  const dir=temporary(t);operate('install',one,dir);
  const file=path.join(dir,one[0].name,'SKILL.md');fs.appendFileSync(file,'\nUser addition\n');
  for(const command of ['update','uninstall'])assert.throws(()=>operate(command,one,dir),/Locally modified/);
  assert.match(fs.readFileSync(file,'utf8'),/User addition/);
});
test('agent link-update file next to installed skills survives install, update, and uninstall',t=>{
  const dir=temporary(t);operate('install',one,dir);
  assert.match(fs.readFileSync(path.join(dir,one[0].name,'references/research-contract.md'),'utf8'),/## Source links[\s\S]*\.spontalign-link-updates\.json/);
  const links=path.join(dir,'.spontalign-link-updates.json');
  const body=JSON.stringify({schema_version:1,updates:[{original_url:'https://example.org/old',current_url:'https://example.org/new',status:'moved',method:'redirect',evidence:'301',checked_at:'2026-12-02'}]},null,2)+'\n';
  fs.writeFileSync(links,body);
  operate('update',one,dir);operate('uninstall',one,dir);
  assert.equal(fs.readFileSync(links,'utf8'),body);
});
test('unowned same-name directory is never overwritten',t=>{
  const dir=temporary(t),dest=path.join(dir,one[0].name);fs.mkdirSync(dest);fs.writeFileSync(path.join(dest,'custom'),'mine');
  assert.throws(()=>operate('install',one,dir),/Unowned destination/);
  assert.equal(fs.readFileSync(path.join(dest,'custom'),'utf8'),'mine');
});
test('batch preflight detects later conflict before installing earlier skills',t=>{
  const dir=temporary(t),selected=catalog.skills.slice(0,2);fs.mkdirSync(path.join(dir,selected[1].name));
  assert.throws(()=>operate('install',selected,dir),/Unowned destination/);
  assert.equal(fs.existsSync(path.join(dir,selected[0].name)),false);
});
test('symlink destinations are refused',t=>{
  if(process.platform==='win32'){t.skip('symlink privileges vary');return;}
  const dir=temporary(t),real=path.join(dir,'real'),link=path.join(dir,'link');fs.mkdirSync(real);fs.symlinkSync(real,link);
  assert.throws(()=>operate('install',one,link),/symlink/);
});
test('tampered ownership cannot traverse outside the target',t=>{
  const dir=temporary(t);fs.writeFileSync(path.join(dir,'.spontalign-autoresearch.json'),JSON.stringify({schema_version:1,name:'SpontAlign-Autoresearch',skills:{'../outside':{files:{}}}}));
  assert.throws(()=>operate('uninstall',one,dir),/Invalid owned skill/);
});
test('dangling unowned symlinks are preserved rather than treated as missing',t=>{
  if(process.platform==='win32'){t.skip('symlink privileges vary');return;}
  const dir=temporary(t),dest=path.join(dir,one[0].name);fs.symlinkSync(path.join(dir,'missing'),dest);
  assert.throws(()=>operate('install',one,dir),/Unowned destination/);
  assert.equal(fs.lstatSync(dest).isSymbolicLink(),true);
});
test('edited release content fails integrity check',t=>{
  const dir=temporary(t),source=path.join(dir,'source'),target=path.join(dir,'target');fs.mkdirSync(source);
  const dest=path.join(source,one[0].path);fs.mkdirSync(path.dirname(dest),{recursive:true});fs.cpSync(path.join(root,one[0].path),dest,{recursive:true});
  fs.copyFileSync(path.join(root,'integrity.json'),path.join(source,'integrity.json'));
  fs.appendFileSync(path.join(dest,'SKILL.md'),'\ntampered');
  assert.throws(()=>operate('install',one,target,{root:source}),/integrity mismatch/);
  assert.equal(fs.existsSync(target),false);
});
test('CLI rejects unknown options and supports alias selection without network',t=>{
  const cli=path.join(root,'packages/spontalign-autoresearch/bin/cli.js');
  const bad=spawnSync(process.execPath,[cli,'install','--typo'],{encoding:'utf8'});assert.notEqual(bad.status,0);
  const good=spawnSync(process.execPath,[cli,'list','--skills','autoresearch','--json'],{encoding:'utf8'});
  assert.equal(good.status,0);assert.equal(JSON.parse(good.stdout)[0].name,one[0].name);
});
test('all registered bundles install, update, and uninstall in an isolated destination',t=>{
  const dir=temporary(t);operate('install',catalog.skills,dir);operate('update',catalog.skills,dir);
  const record=JSON.parse(fs.readFileSync(path.join(dir,'.spontalign-autoresearch.json'),'utf8'));
  assert.equal(Object.keys(record.skills).length,catalog.skills.length);
  for(const skill of catalog.skills)assert.equal(fs.existsSync(path.join(dir,skill.name,'references/research-contract.md')),true);
  operate('uninstall',catalog.skills,dir);
  assert.equal(fs.readdirSync(dir).filter(n=>n.startsWith('sa-')).length,0);
});
test('generated Python bytecode does not block update or enter installed bundles',t=>{
  const dir=temporary(t);operate('install',one,dir);
  const cache=path.join(dir,one[0].name,'__pycache__');fs.mkdirSync(cache);fs.writeFileSync(path.join(cache,'generated.pyc'),'cache');
  operate('update',one,dir);
  assert.equal(fs.existsSync(cache),false);
  operate('uninstall',one,dir);
});

test('all previous release selectors resolve after the authorized revision',()=>{
  const ledger=JSON.parse(fs.readFileSync(path.join(root,'domains/authorized-revisions.json'),'utf8'));
  for(const entry of ledger.skills) for(const selector of [entry.before.name,entry.before.path])
    assert.equal(resolveSkills(catalog,[selector])[0].name,entry.after.name);
});

test('social-science names and paths resolve and instrument resources install together',t=>{
  const selected=catalog.skills.filter(s=>s.domain==='ai-social-science');
  assert.equal(selected.length,76);
  for(const s of selected) for(const selector of [s.name,s.path])
    assert.equal(resolveSkills(catalog,[selector])[0].name,s.name);
  const instrument=resolveSkills(catalog,['sa-ss-validate-questionnaire-routing']);
  const dir=temporary(t);operate('install',instrument,dir);
  for(const rel of ['scripts/check_routing.py','templates/routing-example.json','references/ss-scientific-contract.md'])
    assert.equal(fs.existsSync(path.join(dir,instrument[0].name,rel)),true);
});

test('every pre-social-science selector retains its exact target',()=>{
  const before=JSON.parse(fs.readFileSync(path.join(root,'domains/ai-social-science/baseline-skill-records.json'),'utf8'));
  for(const [name,entry] of Object.entries(before)) for(const selector of [name,entry.path,...entry.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});

test('data-generation names and paths resolve and feature resources install together',t=>{
  const selected=catalog.skills.filter(s=>s.domain==='data-generation-verification-analysis');
  assert.equal(selected.length,76);
  for(const s of selected) for(const selector of [s.name,s.path])
    assert.equal(resolveSkills(catalog,[selector])[0].name,s.name);
  const feature=resolveSkills(catalog,['sa-dgv-fit-features-without-leakage']);
  const dir=temporary(t);operate('install',feature,dir);
  for(const rel of ['scripts/check_feature_contract.py','templates/feature-contract-example.json','references/dgv-scientific-contract.md'])
    assert.equal(fs.existsSync(path.join(dir,feature[0].name,rel)),true);
});

test('every pre-data-generation selector retains its exact target',()=>{
  const before=JSON.parse(fs.readFileSync(path.join(root,'domains/data-generation-verification-analysis/baseline-skill-records.json'),'utf8'));
  for(const [name,entry] of Object.entries(before)) for(const selector of [name,entry.path,...entry.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});


test('economics selectors resolve and standalone policy resources install together',t=>{
  const module=JSON.parse(fs.readFileSync(path.join(root,'domains/economics/module.json'),'utf8'));
  for(const category of module.categories) for(const name of category.skills)
    assert.equal(resolveSkills(catalog,[name])[0].domain,'economics');
  const dir=temporary(t),selected=resolveSkills(catalog,['sa-econ-develop-economic-policy']);
  operate('install',selected,dir);
  for(const relative of ['references/econ-scientific-contract.md','references/method-decision-card.md','references/source-excerpts.json','templates/policy-options.json'])
    assert.equal(fs.existsSync(path.join(dir,selected[0].name,relative)),true);
  operate('update',selected,dir);operate('uninstall',selected,dir);
});
test('every pre-economics selector retains its exact target',()=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/economics/baseline-skill-records.json'),'utf8'));
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});

test('finance selectors resolve and institutional policy resources install together',t=>{
  const module=JSON.parse(fs.readFileSync(path.join(root,'domains/finance/module.json'),'utf8'));
  for(const category of module.categories) for(const name of category.skills)
    assert.equal(resolveSkills(catalog,[name])[0].domain,'finance');
  const dir=temporary(t),selected=resolveSkills(catalog,['sa-fin-develop-financial-policy']);
  operate('install',selected,dir);
  for(const relative of ['references/fin-scientific-contract.md','references/method-decision-card.md','references/source-excerpts.json','templates/policy-options.json'])
    assert.equal(fs.existsSync(path.join(dir,selected[0].name,relative)),true);
  operate('update',selected,dir);operate('uninstall',selected,dir);
});
test('every pre-finance selector retains its exact target',()=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/finance/baseline-skill-records.json'),'utf8'));
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});


test('physics selectors resolve and standalone scientific resources install together',t=>{
  const module=JSON.parse(fs.readFileSync(path.join(root,'domains/physics/module.json'),'utf8'));
  assert.equal(module.skills,70);
  for(const category of module.categories) for(const name of category.skills)
    assert.equal(resolveSkills(catalog,[name])[0].domain,'physics');
  const dir=temporary(t),selected=resolveSkills(catalog,['sa-phy-lead-discovery']);
  operate('install',selected,dir);
  for(const relative of ['references/phy-scientific-contract.md','references/method-decision-card.md','references/source-excerpts.json','references/skill-routing.md','templates/study-record.json','templates/physical-model.json'])
    assert.equal(fs.existsSync(path.join(dir,selected[0].name,relative)),true);
  operate('update',selected,dir);operate('uninstall',selected,dir);
});
test('every pre-physics selector retains its exact target',()=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/physics/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,733);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});


test('biology selectors resolve and standalone unit-audit resources install together',t=>{
  const module=JSON.parse(fs.readFileSync(path.join(root,'domains/biology/module.json'),'utf8'));
  assert.equal(module.skills,76);
  for(const category of module.categories) for(const name of category.skills)
    assert.equal(resolveSkills(catalog,[name])[0].domain,'biology');
  const dir=temporary(t),selected=resolveSkills(catalog,['sa-bio-resolve-biological-replication']);
  operate('install',selected,dir);
  for(const relative of ['references/bio-scientific-contract.md','references/method-decision-card.md','references/source-excerpts.json','templates/study-record.json','templates/biological-model.json','templates/biological-units.csv','scripts/check_biological_units.py'])
    assert.equal(fs.existsSync(path.join(dir,selected[0].name,relative)),true);
  operate('update',selected,dir);operate('uninstall',selected,dir);
});
test('every pre-biology selector retains its exact target',()=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/biology/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,803);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});


test('chemistry selectors resolve and standalone thermodynamic resources install together',t=>{
  const module=JSON.parse(fs.readFileSync(path.join(root,'domains/chemistry/module.json'),'utf8'));
  assert.equal(module.skills,71);
  for(const category of module.categories) for(const name of category.skills)
    assert.equal(resolveSkills(catalog,[name])[0].domain,'chemistry');
  const dir=temporary(t),selected=resolveSkills(catalog,['sa-chem-audit-thermodynamic-consistency']);
  operate('install',selected,dir);
  for(const relative of ['references/chem-scientific-contract.md','references/method-decision-card.md','references/source-excerpts.json','templates/study-record.json','templates/chemical-model.json','templates/thermodynamic-cycle.json','scripts/check_thermodynamic_cycle.py'])
    assert.equal(fs.existsSync(path.join(dir,selected[0].name,relative)),true);
  operate('update',selected,dir);operate('uninstall',selected,dir);
});
test('every pre-chemistry selector retains its exact target',()=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/chemistry/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,879);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
});

test('documented operation scopes and exact definitions survive standalone installation', t => {
  const target=temporary(t);
  const entries=resolveSkills(catalog,['sa-phy-study-photonic-bands','sa-bio-analyze-chromatin-accessibility']);
  operate('install',entries,target);
  for(const entry of entries) {
    const refs=path.join(target,entry.name,'references');
    assert.ok(fs.existsSync(path.join(refs,'documented-scope.md')));
    const inventory=JSON.parse(fs.readFileSync(path.join(refs,'source-use.json'),'utf8'));
    assert.equal(inventory.skill,entry.name);
    const active=inventory.sources.filter(s=>['definition','defined_operation'].includes(s.role));
    if(active.length) {
      const definitions=JSON.parse(fs.readFileSync(path.join(refs,'documented-definitions.json'),'utf8'));
      assert.deepEqual(new Set(definitions.definitions.map(s=>s.source_id)),new Set(active.map(s=>s.source_id)));
    }
  }
});


test('ML/GPU skills install complete versioned source definitions alongside original aliases', t => {
  const target=temporary(t);
  const entries=resolveSkills(catalog,['sa-develop-cuda-python-kernels','sa-study-class-imbalance','sa-build-torchrl-learning-loops','autoresearch']);
  operate('install',entries,target);
  for(const entry of entries) {
    const refs=path.join(target,entry.name,'references');
    const record=JSON.parse(fs.readFileSync(path.join(refs,'source-use.json'),'utf8'));
    assert.equal(record.skill,entry.name);
    const definitions=JSON.parse(fs.readFileSync(path.join(refs,'documented-definitions.json'),'utf8'));
    const defined=new Set(definitions.definitions.map(x=>x.source_id));
    for(const source of record.sources.filter(x=>['definition','defined_operation'].includes(x.role))) assert.ok(defined.has(source.source_id));
    assert.ok(fs.existsSync(path.join(refs,'source-attribution.json')));
  }
  assert.equal(resolveSkills(catalog,['autoresearch'])[0].name,'sa-lead-research');
});

test('agent and security methods preserve old routes and install parallel source scopes', t => {
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/agent-security/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,970);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
  const target=temporary(t);
  const selected=resolveSkills(catalog,['sa-run-durable-research-workflows','sa-calibrate-prediction-sets','sa-build-langchain-agents']);
  operate('install',selected,target);
  for(const entry of selected) {
    const refs=path.join(target,entry.name,'references');
    const prefix=entry.domain==='agent-security'?'':'agent-security-';
    for(const suffix of ['source-excerpts.json','source-use.json','documented-scope.md','documented-definitions.json','source-attribution.json'])
      assert.ok(fs.existsSync(path.join(refs,prefix+suffix)));
    assert.ok(fs.existsSync(path.join(refs,'source-use.json')));
  }
  operate('update',selected,target);operate('uninstall',selected,target);
});

test('journal writing preserves prior routes and installs journal gates with evidence templates', t => {
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/journal-writing/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,984);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
  const target=temporary(t);
  const selected=resolveSkills(catalog,['sa-plan-journal-manuscripts','sa-write-journal-discussions','sa-write-evidence-manuscripts']);
  operate('install',selected,target);
  for(const entry of selected.filter(e=>e.domain==='journal-writing')) {
    const d=path.join(target,entry.name);
    assert.match(fs.readFileSync(path.join(d,'SKILL.md'),'utf8'),/Which journal are you targeting\?/);
    const profile=JSON.parse(fs.readFileSync(path.join(d,'templates/journal-profile.json'),'utf8'));
    assert.equal(profile.journal.verified,false);
    assert.equal(profile.journal.name,'');
    assert.ok(fs.existsSync(path.join(d,'references/journal-contract.md')));
    assert.ok(fs.existsSync(path.join(d,'templates/evidence-ledger.json')));
  }
  assert.ok(fs.existsSync(path.join(target,'sa-write-evidence-manuscripts/references/journal-writing-branch.md')));
  operate('update',selected,target);operate('uninstall',selected,target);
});

test('peer-review skills preserve all prior routes and install isolated role packets with original guidance',t=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/peer-review/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,999);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
  const target=temporary(t),selected=resolveSkills(catalog,['sa-simulate-peer-review','sa-audit-peer-review-revisions','sa-revise-journal-manuscripts']);
  operate('install',selected,target);
  for(const entry of selected.filter(e=>e.domain==='peer-review')) {
    const d=path.join(target,entry.name);
    assert.ok(fs.existsSync(path.join(d,'references/structured-review-checklist.md')));
    assert.ok(fs.existsSync(path.join(d,'templates/reviewer-prompt.md')));
    const plan=JSON.parse(fs.readFileSync(path.join(d,'templates/simulation-plan.json'),'utf8'));
    assert.equal(plan.independent_first_pass,'not_run');assert.equal(plan.venue,'');
    assert.equal(plan.custom_menu_is_exercise_only,true);
    const issues=JSON.parse(fs.readFileSync(path.join(d,'templates/issue-ledger.json'),'utf8'));
    assert.ok(issues.allowed_resolution_statuses.includes('withdrawn'));
  }
  assert.ok(fs.existsSync(path.join(target,'sa-revise-journal-manuscripts/references/peer-review-branch.md')));
  operate('update',selected,target);operate('uninstall',selected,target);
});

test('photonics methods preserve prior selectors and install evidence scopes and power auditor together', t=>{
  const records=JSON.parse(fs.readFileSync(path.join(root,'domains/photonics/baseline-skill-records.json'),'utf8'));
  assert.equal(Object.keys(records).length,1013);
  for(const [name,record] of Object.entries(records)) for(const selector of [name,record.path,...record.aliases])
    assert.equal(resolveSkills(catalog,[selector])[0].name,name);
  const target=temporary(t),selected=resolveSkills(catalog,['sa-poem-audit-optical-power-budgets','sa-poem-interpret-photon-timing-records','sa-qha-simulate-passive-photonics']);
  operate('install',selected,target);
  for(const entry of selected) {
    const d=path.join(target,entry.name),prefix=entry.domain==='photonics'?'':'photonics-';
    for(const name of ['source-excerpts.json','source-use.json','documented-definitions.json','documented-scope.md']) assert.ok(fs.existsSync(path.join(d,'references',prefix+name)));
  }
  const d=path.join(target,'sa-poem-audit-optical-power-budgets');assert.ok(fs.existsSync(path.join(d,'scripts/check_optical_power.py')));
  const record=JSON.parse(fs.readFileSync(path.join(d,'templates/study-record.json'),'utf8'));assert.equal(record.execution_status,'not_executed');assert.equal(record.independent_confirmation,'not_assessed');
  operate('update',selected,target);operate('uninstall',selected,target);
});

test('components manifest partitions all skills into standalone units with valid entry points and guides',()=>{
  const manifest=readComponents(root);
  assert.equal(manifest.total_components,20);
  assert.equal(manifest.total_skills,catalog.skills.length);
  assert.match(manifest.agent_guidance.install_policy,/independent unit/i);
  assert.match(manifest.agent_guidance.manual_fallback,/self-contained/i);
  const seen=new Set();
  for(const comp of manifest.components){
    assert.equal(comp.standalone,true);
    assert.ok(fs.existsSync(path.join(root,comp.entry_path)),`Missing entry_path: ${comp.entry_path}`);
    assert.ok(fs.existsSync(path.join(root,comp.guide)),`Missing guide: ${comp.guide}`);
    assert.ok(fs.existsSync(path.join(root,comp.contract)),`Missing contract: ${comp.contract}`);
    const resolved=resolveComponents(catalog,manifest,[comp.id]);
    assert.equal(resolved.skills.length,comp.skill_count);
    for(const skill of resolved.skills){
      assert.equal(seen.has(skill.name),false,`Duplicate skill across components: ${skill.name}`);
      seen.add(skill.name);
    }
  }
  assert.equal(seen.size,catalog.skills.length);
});

test('installing a standalone component like qml installs only QML skills without core-ml',t=>{
  const cli=path.join(root,'packages/spontalign-autoresearch/bin/cli.js');
  const dir=temporary(t);
  const res=spawnSync(process.execPath,[cli,'install','--components','qml','--target',dir],{encoding:'utf8'});
  assert.equal(res.status,0,res.stderr);
  const installed=JSON.parse(res.stdout)[0].skills;
  assert.equal(installed.length,35);
  assert.ok(installed.includes('sa-qml-lead-discovery'));
  assert.equal(installed.includes('sa-lead-research'),false);
  assert.equal(fs.existsSync(path.join(dir,'sa-qml-lead-discovery/SKILL.md')),true);
  assert.equal(fs.existsSync(path.join(dir,'sa-lead-research')),false);
  const byAlias=spawnSync(process.execPath,[cli,'list','--modules','quantum-machine-learning','--json'],{encoding:'utf8'});
  assert.equal(byAlias.status,0,byAlias.stderr);
  assert.equal(JSON.parse(byAlias.stdout).length,35);
  const rm=spawnSync(process.execPath,[cli,'uninstall','--domains','qml','--target',dir],{encoding:'utf8'});
  assert.equal(rm.status,0,rm.stderr);
  assert.equal(fs.existsSync(path.join(dir,'sa-qml-lead-discovery')),false);
});

test('CLI components and recommend guide agents to minimal units with manual paths',()=>{
  const cli=path.join(root,'packages/spontalign-autoresearch/bin/cli.js');
  const listed=spawnSync(process.execPath,[cli,'components','--json'],{encoding:'utf8'});
  assert.equal(listed.status,0,listed.stderr);
  assert.equal(JSON.parse(listed.stdout).total_components,20);
  const rec=spawnSync(process.execPath,[cli,'recommend','quantum machine learning barren plateau','--json'],{encoding:'utf8'});
  assert.equal(rec.status,0,rec.stderr);
  const payload=JSON.parse(rec.stdout);
  assert.equal(payload.recommendations[0].id,'qml');
  assert.equal(payload.recommendations[0].entry_path,'023-qml-research-design/sa-qml-lead-discovery/SKILL.md');
  assert.match(payload.recommendations[0].install_command,/--components qml/);
  const direct=recommendComponents(catalog,readComponents(root),'photonics fdtd waveguide');
  assert.equal(direct.recommendations[0].id,'photonics');
});

test('CLI installation failures print actionable manual zero-install fallback instructions',t=>{
  const cli=path.join(root,'packages/spontalign-autoresearch/bin/cli.js');
  const dir=temporary(t);
  // Create unowned destination to trigger a real install failure.
  fs.mkdirSync(path.join(dir,'sa-qml-lead-discovery'));
  const conflict=spawnSync(process.execPath,[cli,'install','--components','qml','--target',dir],{encoding:'utf8'});
  assert.notEqual(conflict.status,0);
  assert.match(conflict.stderr,/Error: Unowned destination: sa-qml-lead-discovery/);
  assert.match(conflict.stderr,/Manual fallback \(no installation required\)/);
  assert.match(conflict.stderr,/023-qml-research-design\/sa-qml-lead-discovery\/SKILL\.md/);
  assert.match(conflict.stderr,/docs\/AGENT_INSTALL\.md/);
  // Also verify unsupported agent host returns the selected component's manual paths.
  const badAgent=spawnSync(process.execPath,[cli,'install','--components','qml','--agents','custom-host'],{encoding:'utf8'});
  assert.notEqual(badAgent.status,0);
  assert.match(badAgent.stderr,/Error: Unknown agent destination: custom-host/);
  assert.match(badAgent.stderr,/023-qml-research-design\/sa-qml-lead-discovery\/SKILL\.md/);
});

test('CLI list respects --local without --agents and filters --target by selectors',t=>{
  const cli=path.join(root,'packages/spontalign-autoresearch/bin/cli.js');
  const workdir=temporary(t);
  const localInstall=spawnSync(process.execPath,[cli,'install','--components','qml','--local'],{cwd:workdir,encoding:'utf8'});
  assert.equal(localInstall.status,0,localInstall.stderr);
  const localList=spawnSync(process.execPath,[cli,'list','--local'],{cwd:workdir,encoding:'utf8'});
  assert.equal(localList.status,0,localList.stderr);
  const listed=JSON.parse(localList.stdout);
  assert.equal(listed.length,1);
  assert.equal(listed[0].target,path.join(workdir,'.agents','skills'));
  assert.equal(Object.keys(listed[0].installed.skills).length,35);

  const combined=temporary(t);
  const installBoth=spawnSync(process.execPath,[cli,'install','--components','qml,journal-writing','--target',combined],{encoding:'utf8'});
  assert.equal(installBoth.status,0,installBoth.stderr);
  const filteredList=spawnSync(process.execPath,[cli,'list','--components','qml','--target',combined],{encoding:'utf8'});
  assert.equal(filteredList.status,0,filteredList.stderr);
  const filtered=JSON.parse(filteredList.stdout)[0].installed.skills;
  assert.equal(Object.keys(filtered).length,35);
  assert.ok('sa-qml-lead-discovery' in filtered);
  assert.equal('sa-plan-journal-manuscripts' in filtered,false);
});

test('recommend filters low-score noise for narrow domain queries',()=>{
  const rec=recommendComponents(catalog,readComponents(root),'single cell RNA sequencing');
  assert.equal(rec.recommendations[0].id,'bio');
  assert.equal(rec.recommendations.length,1);
});


