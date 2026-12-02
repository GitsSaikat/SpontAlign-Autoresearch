import * as fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const LOCK = '.spontalign-autoresearch.json';
const SAFE = /^sa-[a-z0-9]+(?:-[a-z0-9]+)*$/;
const lexists = file => fs.lstatSync(file, { throwIfNoEntry: false }) !== undefined;
const generatedCache = name => name === '__pycache__' || name.endsWith('.pyc') || name === '.DS_Store';
const AGENTS = {
  claude: ['.claude/skills', '.claude/skills'], cursor: ['.cursor/skills', '.cursor/skills'],
  codex: ['.codex/skills', '.codex/skills'], gemini: ['.gemini/skills', '.gemini/skills'],
  qwen: ['.qwen/skills', '.qwen/skills'], opencode: ['.opencode/skills', '.config/opencode/skills'],
  openclaw: ['skills', '.openclaw/skills'], agents: ['.agents/skills', '.agents/skills'],
  hermes: ['.hermes/skills', '.hermes/skills'], qoder: ['.qoder/skills', '.qoder/skills'],
};

export function readCatalog(root = ROOT) {
  const catalog = JSON.parse(fs.readFileSync(path.join(root, 'catalog.json'), 'utf8'));
  if (catalog.schema_version !== 1 || !Array.isArray(catalog.skills)) throw new Error('Unsupported catalog');
  return catalog;
}

export function readComponents(root = ROOT) {
  const file = path.join(root, 'components.json');
  if (fs.existsSync(file)) {
    const data = JSON.parse(fs.readFileSync(file, 'utf8'));
    if (data.schema_version !== 1 || !Array.isArray(data.components)) throw new Error('Unsupported components manifest');
    return data;
  }
  const catalog = readCatalog(root);
  const grouped = new Map();
  for (const skill of catalog.skills) {
    const domain = skill.domain ?? null;
    const id = domain ?? 'core-ml';
    if (!grouped.has(id)) grouped.set(id, { id, domain, aliases: domain ? [] : ['core', 'ml'], title: id, standalone: true, when_to_use: '', keywords: [], categories: new Set(), skills: [] });
    const entry = grouped.get(id);
    entry.categories.add(skill.category);
    entry.skills.push(skill);
  }
  const components = [...grouped.values()].map(entry => ({
    id: entry.id,
    domain: entry.domain,
    aliases: entry.aliases,
    title: entry.title,
    standalone: true,
    when_to_use: entry.when_to_use,
    keywords: entry.keywords,
    skill_count: entry.skills.length,
    category_count: entry.categories.size,
    categories: [...entry.categories].sort(),
    entry_skill: entry.skills[0].name,
    entry_path: `${entry.skills[0].path}/SKILL.md`,
    guide: 'docs/RESEARCH_CONTRACT.md',
    contract: 'docs/RESEARCH_CONTRACT.md',
    install_command: `node packages/spontalign-autoresearch/bin/cli.js install --components ${entry.id} --local --agents <agent>`,
    manual_usage: `Read ${entry.skills[0].path}/SKILL.md directly or copy the needed skill folder(s) without running the installer.`,
  }));
  return {
    schema_version: 1,
    name: catalog.name,
    version: catalog.version,
    total_components: components.length,
    total_skills: catalog.skills.length,
    agent_guidance: {
      install_policy: 'Install only the standalone component(s) needed for your research task. Do not default to --all.',
      manual_fallback: 'If installation fails, read, copy, or scrape the needed <category>/<skill-name>/ folder(s) directly from the repository.',
      agent_guide: 'docs/AGENT_INSTALL.md',
    },
    components,
  };
}

export function resolveSkills(catalog, selectors) {
  const aliases = new Map();
  for (const skill of catalog.skills) {
    for (const alias of [skill.name, skill.path, ...skill.aliases]) {
      if (aliases.has(alias) && aliases.get(alias) !== skill.name) throw new Error(`Ambiguous alias: ${alias}`);
      aliases.set(alias, skill.name);
    }
  }
  const wanted = new Set(selectors.map(selector => {
    if (!aliases.has(selector)) throw new Error(`Unknown skill: ${selector}`);
    return aliases.get(selector);
  }));
  return catalog.skills.filter(skill => wanted.has(skill.name));
}

export function resolveComponents(catalog, componentsData, selectors) {
  const lookup = new Map();
  for (const comp of componentsData.components) {
    for (const key of [comp.id, comp.domain, ...(comp.aliases || [])].filter(Boolean)) {
      const normalized = String(key).toLowerCase();
      if (lookup.has(normalized) && lookup.get(normalized).id !== comp.id) throw new Error(`Ambiguous component alias: ${key}`);
      lookup.set(normalized, comp);
    }
  }
  const chosenComponents = [];
  const seenIds = new Set();
  const available = componentsData.components.map(c => c.id).join(', ');
  for (const selector of selectors) {
    const comp = lookup.get(String(selector).toLowerCase());
    if (!comp) throw new Error(`Unknown component: ${selector}. Available components: ${available}`);
    if (!seenIds.has(comp.id)) {
      seenIds.add(comp.id);
      chosenComponents.push(comp);
    }
  }
  const wantedDomains = new Set(chosenComponents.map(c => c.domain ?? null));
  const skills = catalog.skills.filter(skill => wantedDomains.has(skill.domain ?? null));
  return { components: chosenComponents, skills };
}

export function recommendComponents(catalog, componentsData, query) {
  const normalizedQuery = String(query || '').trim().toLowerCase();
  if (!normalizedQuery) throw new Error('Recommend requires a research topic or query string');
  const tokens = [...new Set(normalizedQuery.split(/[^a-z0-9]+/).filter(t => t.length >= 2))];
  const tokenRegexes = tokens.map(t => (t.length <= 4 ? new RegExp(`\\b${t}\\b`) : null));
  const hasToken = (text, idx) => (tokenRegexes[idx] ? tokenRegexes[idx].test(text) : text.includes(tokens[idx]));
  const scored = [];
  for (const comp of componentsData.components) {
    let score = 0;
    const idLower = comp.id.toLowerCase();
    const domainLower = (comp.domain || '').toLowerCase();
    const aliasList = (comp.aliases || []).map(a => a.toLowerCase());
    const titleLower = (comp.title || '').toLowerCase();
    const whenLower = (comp.when_to_use || '').toLowerCase();
    const keywords = (comp.keywords || []).map(k => k.toLowerCase());

    if (tokens.includes(idLower) || normalizedQuery === idLower) score += 20;
    if (domainLower && (normalizedQuery.includes(domainLower) || tokens.includes(domainLower))) score += 16;
    for (const alias of aliasList) {
      if (alias.includes('-') ? normalizedQuery.includes(alias) : tokens.includes(alias)) score += 14;
    }
    for (const kw of keywords) {
      if (kw.includes(' ') || kw.includes('-')) {
        if (normalizedQuery.includes(kw)) score += 10;
      } else if (tokens.includes(kw)) {
        score += 8;
      }
    }
    for (let i = 0; i < tokens.length; i++) {
      if (hasToken(titleLower, i)) score += 4;
      if (hasToken(whenLower, i)) score += 2;
    }

    const domainSkills = catalog.skills.filter(s => (s.domain ?? null) === (comp.domain ?? null));
    const matchedSkills = domainSkills
      .map(s => {
        const hay = `${s.name} ${s.title} ${s.purpose} ${s.description}`.toLowerCase();
        const skillScore = tokens.reduce((acc, _, i) => acc + (hasToken(hay, i) ? 1 : 0), 0);
        return { skill: s, skillScore };
      })
      .filter(x => x.skillScore > 0)
      .sort((a, b) => b.skillScore - a.skillScore || a.skill.name.localeCompare(b.skill.name));

    score += Math.min(matchedSkills.slice(0, 5).reduce((acc, x) => acc + x.skillScore, 0), 12);

    if (score > 0) {
      scored.push({
        id: comp.id,
        title: comp.title,
        score,
        standalone: true,
        skill_count: comp.skill_count,
        entry_skill: comp.entry_skill,
        entry_path: comp.entry_path,
        guide: comp.guide,
        contract: comp.contract,
        when_to_use: comp.when_to_use,
        install_command: comp.install_command,
        manual_usage: comp.manual_usage,
        top_skills: matchedSkills.slice(0, 5).map(x => ({
          name: x.skill.name,
          path: `${x.skill.path}/SKILL.md`,
          purpose: x.skill.purpose,
        })),
      });
    }
  }
  scored.sort((a, b) => b.score - a.score || a.id.localeCompare(b.id));
  const topScore = scored.length ? scored[0].score : 0;
  const minScore = topScore >= 16 ? Math.max(6, Math.floor(topScore * 0.3))
    : topScore >= 4 ? Math.max(2, Math.floor(topScore * 0.3))
    : 1;
  const filtered = scored.filter(item => item.score >= minScore);
  return {
    query: String(query).trim(),
    agent_guidance: componentsData.agent_guidance,
    recommendations: filtered.slice(0, 5),
  };
}

export function formatManualFallback(context = {}) {
  const lines = [
    '',
    'Manual fallback (no installation required):',
    'Every skill folder in SpontAlign-Autoresearch is self-contained. If installation fails, do not block the task — use, copy, or scrape only the needed part of the library directly:',
  ];
  const components = context.components || [];
  const skills = context.skills || [];
  if (components.length) {
    lines.push('  1. Selected standalone component(s):');
    for (const c of components) {
      lines.push(`     - ${c.id} (${c.skill_count} skills): start at ${c.entry_path} | guide: ${c.guide}`);
    }
  }
  if (skills.length) {
    const preview = skills.slice(0, 8).map(s => `${s.path}/SKILL.md`);
    lines.push(`  ${components.length ? '2' : '1'}. Read or copy only the needed skill folder(s) directly (${skills.length} selected):`);
    for (const p of preview) lines.push(`     - ${p}`);
    if (skills.length > preview.length) {
      lines.push(`     - ... and ${skills.length - preview.length} more (see components.json or catalog.json for full paths)`);
    }
  } else {
    lines.push('  1. Inspect components.json (20 standalone domain units) or catalog.json to find only the component or skill folder(s) you need.');
    lines.push('  2. Read <category>/<skill-name>/SKILL.md together with its local references/, templates/, and scripts/ directly in place, or copy/scrape just those folder(s) into your agent skills directory.');
  }
  lines.push('  - Tip: Components are independent (e.g., QML research only needs `qml`, not `core-ml`).');
  lines.push('  - Full manual & zero-install instructions: docs/AGENT_INSTALL.md');
  return lines.join('\n');
}

function regularTree(dir) {
  if (fs.lstatSync(dir).isSymbolicLink() || !fs.statSync(dir).isDirectory()) throw new Error(`Not a regular directory: ${dir}`);
  const files = {};
  function visit(current) {
    for (const item of fs.readdirSync(current, { withFileTypes: true }).sort((a,b) => a.name.localeCompare(b.name))) {
      if (generatedCache(item.name)) continue;
      const full = path.join(current, item.name);
      if (item.isSymbolicLink()) throw new Error(`Refusing symbolic link: ${full}`);
      if (item.isDirectory()) visit(full);
      else if (item.isFile()) files[path.relative(dir, full).split(path.sep).join('/')] = crypto.createHash('sha256').update(fs.readFileSync(full)).digest('hex');
      else throw new Error(`Unsupported file: ${full}`);
    }
  }
  visit(dir);
  return files;
}

function sameTree(a, b) {
  return JSON.stringify(Object.entries(a).sort()) === JSON.stringify(Object.entries(b).sort());
}

function ensureSafeAncestors(target) {
  let current = target;
  while (true) {
    if (lexists(current) && fs.lstatSync(current).isSymbolicLink()) throw new Error(`Refusing symlink ancestor: ${current}`);
    const parent = path.dirname(current);
    if (parent === current) return;
    current = parent;
  }
}

function readInstalled(target) {
  const file = path.join(target, LOCK);
  if (!lexists(file)) return { schema_version: 1, name: 'SpontAlign-Autoresearch', skills: {} };
  if (fs.lstatSync(file).isSymbolicLink()) throw new Error('Refusing symlink ownership record');
  const state = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (state.schema_version !== 1 || state.name !== 'SpontAlign-Autoresearch' || !state.skills || Array.isArray(state.skills)) throw new Error('Invalid ownership record');
  for (const [name, record] of Object.entries(state.skills)) {
    if (!SAFE.test(name) || !record.files || typeof record.files !== 'object') throw new Error('Invalid owned skill record');
    for (const [rel, digest] of Object.entries(record.files)) {
      if (!rel || rel.split('/').some(x => x === '..' || x === '.' || !x) || path.isAbsolute(rel) || !/^[a-f0-9]{64}$/.test(digest)) throw new Error('Invalid owned file record');
    }
  }
  return state;
}

function readIntegrityIndex(root) {
  const integrity = JSON.parse(fs.readFileSync(path.join(root, 'integrity.json'), 'utf8'));
  const expectedCounts = new Map();
  for (const key of Object.keys(integrity.files)) {
    const first = key.indexOf('/');
    if (first <= 0) continue;
    const second = key.indexOf('/', first + 1);
    if (second <= first + 1) continue;
    const prefix = key.slice(0, second);
    expectedCounts.set(prefix, (expectedCounts.get(prefix) || 0) + 1);
  }
  return { integrity, expectedCounts };
}

export function operate(command, selected, target, { dryRun = false, root = ROOT } = {}) {
  if (!['install','update','uninstall'].includes(command)) throw new Error(`Unknown operation: ${command}`);
  target = path.resolve(target);
  ensureSafeAncestors(target);
  const state = readInstalled(target);
  // Load release integrity once per operation rather than once per skill.
  let integrityIndex = null;
  // Preflight every selected operation before any mutation.
  const plan = [];
  for (const skill of selected) {
    if (!SAFE.test(skill.name)) throw new Error('Invalid skill name');
    const dest = path.join(target, skill.name);
    const prior = state.skills[skill.name];
    const exists = lexists(dest);
    if (exists && !prior) throw new Error(`Unowned destination: ${skill.name}`);
    if (exists && !sameTree(regularTree(dest), prior.files)) throw new Error(`Locally modified destination: ${skill.name}`);
    if (command !== 'install' && !prior) throw new Error(`Not installed by this tool: ${skill.name}`);
    if (command === 'uninstall') { plan.push({ skill, dest, exists }); continue; }
    const source = path.resolve(root, skill.path);
    if (!source.startsWith(path.resolve(root) + path.sep)) throw new Error('Source path escapes release');
    const files = regularTree(source);
    if (!files['SKILL.md']) throw new Error(`Missing source SKILL.md: ${skill.name}`);
    if (!integrityIndex) integrityIndex = readIntegrityIndex(root);
    const { integrity, expectedCounts } = integrityIndex;
    for (const [rel, digest] of Object.entries(files)) {
      if (integrity.files[`${skill.path}/${rel}`] !== digest) throw new Error(`Release integrity mismatch: ${skill.name}/${rel}`);
    }
    const expectedCount = expectedCounts.get(skill.path) || 0;
    if (expectedCount !== Object.keys(files).length) throw new Error(`Incomplete release skill: ${skill.name}`);
    plan.push({ skill, dest, exists, source, files });
  }
  if (dryRun || !plan.length) return { command, target, dry_run: dryRun, skills: plan.map(p => p.skill.name) };
  fs.mkdirSync(target, { recursive: true });
  const guard = path.join(target, '.sa-operation.lock');
  try { fs.mkdirSync(guard); } catch { throw new Error(`Another operation or stale lock exists at ${guard}; inspect it before retrying`); }
  let stage;
  const moved = [], written = [];
  try {
    // Recheck after obtaining the lock to prevent stale ownership decisions.
    if (JSON.stringify(readInstalled(target)) !== JSON.stringify(state)) throw new Error('Ownership changed during planning');
    stage = fs.mkdtempSync(path.join(target, '.sa-stage-'));
    for (const p of plan) {
      const nowExists = lexists(p.dest);
      if (nowExists !== p.exists || (nowExists && !sameTree(regularTree(p.dest), state.skills[p.skill.name].files))) throw new Error(`Destination changed: ${p.skill.name}`);
      if (p.source) {
        fs.cpSync(p.source, path.join(stage, p.skill.name), { recursive: true, filter: source => !generatedCache(path.basename(source)) });
        if (!sameTree(regularTree(path.join(stage, p.skill.name)), p.files)) throw new Error(`Source changed: ${p.skill.name}`);
      }
    }
    const next = structuredClone(state);
    next.version = readCatalog(root).version;
    for (const p of plan) {
      if (p.exists) {
        const backup = path.join(stage, `${p.skill.name}.backup`);
        fs.renameSync(p.dest, backup); moved.push([p.dest, backup]);
      }
      if (command === 'uninstall') delete next.skills[p.skill.name];
      else {
        fs.renameSync(path.join(stage, p.skill.name), p.dest); written.push(p.dest);
        next.skills[p.skill.name] = { version: next.version, path: p.skill.path, files: p.files };
      }
    }
    const lockTemp = path.join(stage, 'ownership.json');
    fs.writeFileSync(lockTemp, JSON.stringify(next, null, 2) + '\n');
    fs.renameSync(lockTemp, path.join(target, LOCK));
  } catch (error) {
    for (const dest of written.reverse()) fs.rmSync(dest, { recursive: true, force: true });
    for (const [dest, backup] of moved.reverse()) fs.renameSync(backup, dest);
    throw error;
  } finally {
    if (stage) fs.rmSync(stage, { recursive: true, force: true });
    fs.rmdirSync(guard);
  }
  return { command, target, dry_run: false, skills: plan.map(p => p.skill.name) };
}

function parse(argv) {
  const options = { command: 'help', components: [], skills: [], categories: [], agents: [], query: [] };
  if (argv.length && !argv[0].startsWith('-')) options.command = argv.shift();
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (['--all','--local','--global','--dry-run','--json'].includes(arg)) options[arg.slice(2)] = true;
    else if (['--components','--modules','--domains','--skills','--categories','--agents','--target'].includes(arg)) {
      const value = argv[++i];
      if (!value || value.startsWith('--')) throw new Error(`Missing value for ${arg}`);
      if (arg === '--target') options.target = value;
      else if (['--components','--modules','--domains'].includes(arg)) options.components.push(...value.split(',').filter(Boolean));
      else options[arg.slice(2)].push(...value.split(',').filter(Boolean));
    } else if (['--help','-h'].includes(arg)) options.command = 'help';
    else if (['--version','-v'].includes(arg)) options.command = 'version';
    else if (options.command === 'recommend' && !arg.startsWith('-')) options.query.push(arg);
    else throw new Error(`Unknown option: ${arg}`);
  }
  if (options.local && options.global) throw new Error('Choose --local or --global');
  if (options.target && (options.agents.length || options.local || options.global)) throw new Error('--target cannot be combined with agent destinations');
  if (options.all && (options.components.length || options.skills.length || options.categories.length)) throw new Error('--all cannot be combined with selectors');
  return options;
}

export function main(argv) {
  const options = parse([...argv]);
  const catalog = readCatalog();
  const componentsData = readComponents();
  if (options.command === 'version') {
    console.log(`SpontAlign-Autoresearch ${catalog.version}`); return;
  }
  if (options.command === 'help') {
    console.log([
      `SpontAlign-Autoresearch ${catalog.version}`,
      'Commands: components, recommend <topic>, list, install, update, uninstall',
      'Selectors: --components id[,id] (aliases: --modules, --domains) | --categories cat[,cat] | --skills name[,name] | --all',
      'Destinations: --target PATH | --local/--global --agents claude[,codex,cursor,gemini,...]',
      'Options: --dry-run --json --version --help',
      '',
      'Agent guidance:',
      '- Each component is standalone. Choose ONLY what your research requires (e.g. `--components qml` installs 35 QML skills without `core-ml`).',
      '- Run `components` or `recommend "<topic>"` first to select the minimal unit; avoid `--all` unless explicitly requested.',
      '- If installation fails, every skill folder (<category>/<skill-name>/) is self-contained: read, copy, or scrape it directly without installing (see docs/AGENT_INSTALL.md).',
    ].join('\n')); return;
  }
  if (options.command === 'components') {
    if (options.json) {
      console.log(JSON.stringify(componentsData, null, 2)); return;
    }
    console.log(`SpontAlign-Autoresearch ${catalog.version} — ${componentsData.total_components} standalone components (${componentsData.total_skills} skills)`);
    console.log('Agent guidance: Install only the component(s) needed for your task (e.g., `--components qml` for QML without `core-ml`).\n');
    for (const c of componentsData.components) {
      console.log(`${c.id.padEnd(16)} ${String(c.skill_count).padStart(3)} skills  entry=${c.entry_skill.padEnd(34)}  ${c.title}`);
    }
    console.log('\nRun with `--json` for full selection criteria, categories, and direct manual-use paths. See docs/AGENT_INSTALL.md.');
    return;
  }
  if (options.command === 'recommend') {
    const result = recommendComponents(catalog, componentsData, options.query.join(' '));
    if (options.json) {
      console.log(JSON.stringify(result, null, 2)); return;
    }
    if (!result.recommendations.length) {
      console.log(`No direct component match for "${result.query}". Run \`components\` or inspect components.json to choose a unit.`);
      return;
    }
    console.log(`Recommended standalone component(s) for "${result.query}" (install only what you need):`);
    for (const rec of result.recommendations) {
      console.log(`\n- ${rec.id} (${rec.title}, ${rec.skill_count} skills)`);
      console.log(`  Install: ${rec.install_command}`);
      console.log(`  Manual (no install): read ${rec.entry_path} (guide: ${rec.guide})`);
      if (rec.top_skills.length) console.log(`  Top matching skills: ${rec.top_skills.map(s => s.name).join(', ')}`);
    }
    return;
  }
  if (!['list','install','update','uninstall'].includes(options.command)) throw new Error(`Unknown command: ${options.command}`);
  for (const cat of options.categories) if (!catalog.categories.includes(cat)) throw new Error(`Unknown category: ${cat}`);
  const resolvedComp = options.components.length ? resolveComponents(catalog, componentsData, options.components) : { components: [], skills: [] };
  let selected = [...resolvedComp.skills];
  if (options.skills.length) selected.push(...resolveSkills(catalog, options.skills));
  selected.push(...catalog.skills.filter(s => options.categories.includes(s.category)));
  selected = [...new Map(selected.map(s => [s.name,s])).values()];
  if (options.command === 'list' && !options.target && !options.agents.length && !options.local && !options.global) {
    const skills = selected.length ? selected : catalog.skills;
    if (options.json) console.log(JSON.stringify(skills, null, 2));
    else for (const skill of skills) console.log(`${skill.category}\t${skill.name}\t${skill.purpose}`);
    return;
  }
  const targets = options.target ? [path.resolve(options.target)] : (options.agents.length ? options.agents : ['agents']).map(agent => {
    if (!AGENTS[agent]) {
      const err = new Error(`Unknown agent destination: ${agent}`);
      err.fallback = { command: options.command, components: resolvedComp.components, skills: selected };
      throw err;
    }
    return path.join(options.global ? os.homedir() : process.cwd(), AGENTS[agent][options.global ? 1 : 0]);
  });
  const results = [];
  for (const target of [...new Set(targets)]) {
    if (options.command === 'list') {
      const installed = readInstalled(target);
      if (selected.length) {
        const allow = new Set(selected.map(s => s.name));
        installed.skills = Object.fromEntries(Object.entries(installed.skills).filter(([name]) => allow.has(name)));
      }
      results.push({ target, installed });
      continue;
    }
    const chosen = selected.length ? selected : options.command === 'install' ? (options.all ? catalog.skills : null) : catalog.skills.filter(s => readInstalled(target).skills[s.name]);
    if (!chosen) {
      const err = new Error('Install requires --components, --categories, --skills, or --all (prefer --components for a single research area)');
      err.fallback = { command: options.command, components: resolvedComp.components, skills: selected, target };
      throw err;
    }
    try {
      results.push(operate(options.command, chosen, target, { dryRun: Boolean(options['dry-run']) }));
    } catch (error) {
      error.fallback = { command: options.command, components: resolvedComp.components, skills: chosen, target };
      throw error;
    }
  }
  console.log(JSON.stringify(results, null, 2));
}
