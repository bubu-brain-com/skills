"""Build or verify a portable skill from an explicit set of source files. Python 3.10+."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha3(data):
    return hashlib.sha3_512(data).hexdigest()


def sha(data):
    return 'sha256:' + hashlib.sha256(data).hexdigest()


def inspect(files, name, version):
    require(re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name) and len(name) <= 64, 'invalid name')
    require(re.fullmatch(r'\d+\.\d+\.\d+-mrna', version), 'invalid version')
    refs = sorted(k for k in files if k.startswith('references/'))
    require(refs, 'no guides')
    for path, data in files.items():
        require(path in ('SKILL.md', 'README.md') or re.fullmatch(r'(references/[a-z0-9-]+\.md|scripts/[a-z0-9-]+\.py)', path), path)
        require(data.strip() and b'\r' not in data and not data.startswith(b'\xef\xbb\xbf'), path)
        text = data.decode('utf-8')
        if path.endswith('.md'):
            require(not re.search(r'(?i)\b(todo|tbd|fixme|xxx|lorem ipsum)\b|/home/|/Users/|[A-Za-z]:\\|TO_CREATOR|ghp_\w{20,}', text), path)
        if path == 'SKILL.md' or path in refs:
            require(len(text.split()) * 6 <= (2000 if path == 'SKILL.md' else 3000), 'word budget: ' + path)
            for target in re.findall(r'(?:references|scripts)/[a-zA-Z0-9_./-]+', text):
                require(target in files, 'missing ' + target)
    core = files['SKILL.md']
    head, sep, body = core.decode().partition('\n---\n')
    require(sep and head.startswith('---\n') and body.strip(), 'frontmatter')
    for field, value in [('name', name), ('version', version)]:
        require(re.findall('^'+field+': (.+)$', head, re.M) == [value], field)
    description = re.search(r'^description: (.+(?:\n  [^\n]+)*)', head, re.M)
    require(description and 0 < len(description[1].strip('|> \n')) <= 1024, 'description')
    declared = re.findall(r'^    transcripts: \[([^\]]+)\]$', head, re.M)
    stems = [Path(p).stem for p in refs]
    require(len(declared) == 1 and sorted(n.strip() for n in declared[0].split(',')) == stems, 'guide list')
    defaults = re.findall(r'^    default-transcript: (.+)$', head, re.M)
    require(len(defaults) == 1 and defaults[0] in stems, 'default guide')
    require(all(p in body for p in refs), 'unreachable guide')
    pattern = rb'(?m)^\xcf\x80-anchor: [0-9a-f]{16}$'
    pending, count = re.subn(pattern, lambda _: b'\xcf\x80-anchor: PENDING', core)
    require(count == 1 and re.search(pattern, head.encode()), 'anchor field')
    anchor = sha3(':'.join([sha3(pending)] + [sha3(files[k]) for k in refs]).encode())[:16]
    core = re.sub(pattern, lambda _: b'\xcf\x80-anchor: ' + anchor.encode(), core)
    return core, dict(coreHash=sha(core), coreSha3_512='sha3-512:' + sha3(core), piAnchor=anchor,
                      transcripts={k: sha(files[k]) for k in refs},
                      assets={k: sha(v) for k, v in sorted(files.items()) if k not in refs and k != 'SKILL.md'})


def collect(folder):
    files = {}
    for p in folder.rglob('*'):
        require(not p.is_symlink() and not getattr(p,'is_junction',lambda: False)(), 'linked input')
        if p.is_file():
            files[p.relative_to(folder).as_posix()] = p.read_bytes()
    return files


def verify(files, name):
    files = files.copy()
    lock = json.loads(files.pop(name + '.lock.json'))
    require(lock['skill'] == name, 'lock name')
    ver = lock['activeVersion']
    core, entry = inspect(files, name, ver)
    require(core == files['SKILL.md'], 'anchor mismatch')
    require(lock['versions'][ver] == entry, 'lock mismatch')
    print(name, ver, entry['piAnchor'], len(entry['transcripts']), 'guides: OK')


def build(folder, out):
    require(folder.resolve() not in out.resolve().parents and out.suffix == '.zip', 'use an external ZIP path')
    name = folder.name
    files = collect(folder)
    lockfile = name + '.lock.json'
    lock = json.loads(files.pop(lockfile)) if lockfile in files else dict(skill=name, versions={}, history=[])
    version = re.search(rb'(?m)^version: (.+)$', files['SKILL.md']).group(1).decode()
    require(version not in lock['versions'], 'use a new version')
    files['SKILL.md'], lock['versions'][version] = inspect(files, name, version)
    if 'activeVersion' in lock:
        lock['history'].append(dict(version=lock['activeVersion'], supersededBy=version))
    lock.update(activeVersion=version, immutableCore=True)
    files[lockfile] = (json.dumps(lock, indent=2, ensure_ascii=False)+'\n').encode()
    verify(files, name)
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as archive:
        for path, data in sorted(files.items()):
            archive.writestr(zipfile.ZipInfo(name+'/'+path), data)
    with zipfile.ZipFile(buf) as archive:
        require(archive.testzip() is None, 'archive CRC')
        verify({p.split('/',1)[1]: archive.read(p) for p in archive.namelist()}, name)
    with out.open('xb') as f:
        f.write(buf.getvalue())
    print(out.name, sha(buf.getvalue()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--build', type=Path, metavar='NEW_ZIP')
    args = parser.parse_args()
    if args.build:
        build(args.folder, args.build)
    else:
        verify(collect(args.folder), args.folder.name)
