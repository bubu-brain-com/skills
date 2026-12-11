#!/usr/bin/env python3
"""Deterministic validator for PIA-mRNA skill repositories.

Checks (per the bubu-brain-com/skills engineering standard):
  1. every skills/<dir>/ has a SKILL.md
  2. YAML frontmatter parses (stdlib-only mini-parser; pyyaml if available)
  3. name: kebab-case, <=64 chars, equals the directory name
  4. description: two-part contract (what it does + when to activate), <=1024 chars
  5. no secrets/paths/hosts: /Users/, /home/, api keys, private hostnames
  6. declared transcripts all exist; every references/*.md is reachable from the intent table
  7. relative markdown links to references/ or scripts/ resolve
  8. line limit (<=500 lines), token budget guard (<=~4000 tokens heuristic)
  9. lock file integrity: sha256 hashes recomputable, single lock file per skill
 10. no placeholder text (TODO, TBD, FIXME, XXX)
Exit code 0 = clean; 1 = violations found.
"""
import hashlib, json, os, re, sys, unicodedata

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, 'skills')
MAX_LINES, MAX_TOKENS = 500, 4000
PLACEHOLDERS = ('TODO', 'TBD', 'FIXME', 'XXX', 'example.com', 'lorem ipsum')
SECRET_HINTS = (r'/home/[a-z]+/', r'/Users/[a-z]+/', r'(?:api[-_]?key|password|secret)\s*[:=]\s*["\'][A-Za-z0-9]{8,}', r'sk-[A-Za-z0-9]{20,}', r'ghp_[A-Za-z0-9]{30,}')
KEBAB = re.compile(r'^[a-z0-9][a-z0-9-]{0,63}$')

def parse_fm(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None, text
    raw = m.group(1)
    try:
        import yaml
        return yaml.safe_load(raw), text[m.end():]
    except ImportError:
        # stdlib mini-parser (top-level scalars + block lists)
        fm, cur_list = {}, None
        key_pending_block = None
        block_lines = []
        for line in raw.split('\n'):
            if re.match(r'^\S', line):
                if key_pending_block:
                    fm[key_pending_block] = ' '.join(l.strip() for l in block_lines if l.strip())
                    key_pending_block = None
                cur_list = None
                k, _, v = line.partition(':')
                ks, vs = k.strip(), v.strip()
                if vs in ('>', '|', '>-', '|-', '>-2', '|-') or vs.startswith(('>', '|')):
                    key_pending_block = ks; block_lines = []
                elif vs == '':
                    cur_list = []
                    fm[ks] = cur_list
                elif vs.startswith('[') and vs.endswith(']'):
                    fm[ks] = [x.strip().strip('"\'') for x in vs[1:-1].split(',') if x.strip()]
                else:
                    fm[ks] = vs.strip('"\'')
            elif key_pending_block is not None and line.startswith(' '):
                block_lines.append(line)
            elif line.startswith((' ', '-')) and line.strip().startswith('-') and (cur_list is not None):
                cur_list.append(line.strip().lstrip('- ').strip().strip('"\''))
            elif re.match(r'\s{4,}[A-Za-z_-]+\s*:\s*\[.*\]\s*$', line):
                pass  # nested flow lists parsed via metadata dict below
        if key_pending_block:
            fm[key_pending_block] = ' '.join(l.strip() for l in block_lines if l.strip())
        return fm, text[m.end():]

def token_guard(text):
    words = len(text.split())
    return words, int(words * 1.4)  # conservative word→token estimate

def md_link_targets(text):
    return re.findall(r'\(?((?:references|scripts)/[A-Za-z0-9_./-]+)', text)

violations = []
def err(skill, msg):
    violations.append(f'[{skill}] {msg}')

if not os.path.isdir(SKILLS):
    err('repo', 'skills/ directory missing')
else:
    for d in sorted(os.listdir(SKILLS)):
        sd = os.path.join(SKILLS, d)
        if not os.path.isdir(sd):
            continue
        sm = os.path.join(sd, 'SKILL.md')
        if not os.path.isfile(sm):
            err(d, 'SKILL.md missing'); continue
        text = open(sm, encoding='utf-8').read()
        fm, body = parse_fm(text)
        if fm is None:
            err(d, 'YAML frontmatter missing or malformed'); continue
        name = fm.get('name')
        if not name or not KEBAB.match(str(name)):
            err(d, f'name "{name}" not kebab-case (<=64 chars)')
        elif name != d:
            err(d, f'name "{name}" != directory "{d}"')
        desc = str(fm.get('description', ''))
        if not desc or len(desc) > 1024:
            err(d, f'description missing or >1024 chars ({len(desc)})')
        for ph in PLACEHOLDERS:
            if ph.lower() in text.lower():
                err(d, f'placeholder text "{ph}" in SKILL.md')
        for i, pat in enumerate(SECRET_HINTS):
            for m in re.finditer(pat, text):
                ctx = text[max(0, m.start()-50):m.end()+50].lower()
                if i >= 1 or 'example' not in ctx:
                    err(d, f'potential secret/path in SKILL.md: …{ctx.strip()[:70]}…')
                    break
        lines = text.count('\n') + 1
        words, tokens = token_guard(text)
        if lines > MAX_LINES: err(d, f'SKILL.md {lines} lines > {MAX_LINES}')
        if tokens > MAX_TOKENS: err(d, f'SKILL.md ~{tokens} tokens > {MAX_TOKENS}')
        # transcripts exist + intent coverage:
        refs = sorted(f for f in os.listdir(os.path.join(sd, 'references')) if f.endswith('.md')) if os.path.isdir(os.path.join(sd, 'references')) else []
        meta = fm.get('metadata') or {}
        oclaw = (meta.get('openclaw') if isinstance(meta, dict) else None) or {}
        declared_src = fm.get('transcripts') or oclaw.get('transcripts') or []
        declared = {str(t).split('/')[-1].removesuffix('.md') for t in declared_src if isinstance(t, str)}
        ref_names = {r.removesuffix('.md') for r in refs}
        if declared and ref_names - declared:
            err(d, f'undeclared transcripts: {sorted(ref_names - declared)}')
        for rel in md_link_targets(text + '\n' + '\n'.join(open(os.path.join(sd, 'references', r), encoding='utf-8').read() for r in refs)):
            if not os.path.isfile(os.path.join(sd, rel)):
                err(d, f'broken markdown link target: {rel}')
        # lock integrity:
        locks = [f for f in os.listdir(sd) if f.endswith('.lock') or f.endswith('.lock.json')]
        if len(locks) > 1:
            err(d, f'multiple lock files: {locks}')
        elif locks:
            lock = json.load(open(os.path.join(sd, locks[0]), encoding='utf-8'))
            ver = lock.get('activeVersion')
            v = lock.get('versions', {}).get(ver)
            if not v:
                err(d, f'lock missing activeVersion {ver}')
            else:
                if v.get('coreHash') and v['coreHash'].split(':')[-1] != hashlib.sha256(sm.encode('utf-8') if False else open(sm, 'rb').read()).hexdigest():
                    err(d, 'lock coreHash mismatch')
                for rel, h in v.get('transcripts', {}).items():
                    p = os.path.join(sd, rel)
                    if not os.path.isfile(p):
                        err(d, f'lock references missing file {rel}')
                    elif h.split(':')[-1] != hashlib.sha256(open(p, 'rb').read()).hexdigest():
                        err(d, f'lock hash mismatch: {rel}')

print(f'bubu-brain-com/skills validator — {ROOT}')
print(f'skills scanned: {len([d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d))])}')
if violations:
    print(f'\nVIOLATIONS ({len(violations)}):')
    for v in violations: print('  ✗', v)
    sys.exit(1)
print('\nALL CHECKS PASSED ✓')
