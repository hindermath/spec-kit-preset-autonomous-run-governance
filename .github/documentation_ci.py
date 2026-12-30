"""Read the pull request as Git objects. Do not execute code from the candidate."""
import argparse
import fnmatch
import json
from pathlib import Path
import re
import subprocess
import sys
import documentation_impact as impact

RECORD = '.github/documentation-impact.json'
POLICY = '.github/documentation-paths.json'
BOT_FILES = ('package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'Cargo.lock',
             'uv.lock', 'poetry.lock', 'go.sum', 'packages.lock.json', 'Package.resolved')


def git(*args):
    return subprocess.check_output(['git', *args])


def snapshot(base, head, evidence=RECORD):
    for ref in (base, head):
        impact.require(re.fullmatch('[0-9a-f]{40}', ref), 'full commit SHA required')
    start = git('merge-base', base, head).decode().strip()
    if start != base:
        print('Reviewing changes since merge base', start)
    # Modes are checked separately from content. No filesystem reads via candidate paths.
    def tree(ref):
        result = {}
        for raw in git('ls-tree', '-r', '-z', ref).split(b'\0'):
            if raw:
                attr, name = raw.split(b'\t', 1)
                mode, kind, oid = attr.decode().split()
                result[name.decode()] = (mode, kind, oid)
        return result

    old, new = tree(start), tree(head)
    changed = sorted(p for p in set(old) | set(new) if old.get(p) != new.get(p))
    cache = {}

    def blob(tree_map, name):
        impact.path(name)
        impact.require(name in tree_map, 'missing file: ' + name)
        mode, kind, oid = tree_map[name]
        impact.require(kind == 'blob' and mode in ('100644', '100755'), 'regular files only: ' + name)
        if oid not in cache:
            cache[oid] = git('cat-file', 'blob', oid)
        return cache[oid]

    def read(name):
        return blob(new, name)

    read.directory = lambda folder: any(key.startswith(folder + '/') for key in new)
    delta = {p: (blob(old, p) if p in old else None, read(p) if p in new else None)
             for p in changed if p != evidence}
    return delta, read, evidence in changed, (impact.load(blob(old, POLICY)) if POLICY in old else {})


def recommendations(paths, mapping):
    return sorted({doc for pattern, docs in mapping.items()
                   if any(fnmatch.fnmatchcase(p, pattern) for p in paths) for doc in docs})


def check_event(event, paths, changed, record):
    pr = event['pull_request']
    owner = pr['user']['login']
    if not changed and paths and owner == 'dependabot[bot]' and pr['user']['type'] == 'Bot':
        impact.require(all(p.split('/')[-1] in BOT_FILES and a and b for p, (a, b) in paths.items()),
                       'only existing lockfile refreshes qualify')
        return 'NoUpdateRequired: Dependabot only changed existing lockfiles, no API or example files'
    if (not changed and owner == 'github-actions[bot]' and pr['user']['type'] == 'Bot'
            and pr['head']['ref'].startswith('release-please--') and
            set(paths) == {'.release-please-manifest.json', 'CHANGELOG.md'}):
        impact.require(all(a and b and a != b for a, b in paths.values()), 'empty release delta')
        return 'GeneratedUpdate: Release Please changed manifest and changelog together'
    impact.require(changed, 'missing updated ' + RECORD)
    body = pr.get('body') or ''
    choices = re.findall(r'(?m)^\s*[-*] \[[xX]\]\s+\x60?(UpdateRequired|NoUpdateRequired|FollowUp|GeneratedUpdate)\b', body)
    impact.require(sorted(choices) == sorted(e['decision'] for e in record['entries']),
                   'one matching checked PR decision per change required')
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base')
    parser.add_argument('--head')
    parser.add_argument('--event', type=Path)
    parser.add_argument('--inventory', action='store_true')
    parser.add_argument('--evidence', default=RECORD)
    args = parser.parse_args()
    event = impact.load(args.event.read_bytes()) if args.event else None
    if event:
        pr = event['pull_request']
        args.base, args.head = pr['base']['sha'], pr['head']['sha']
    paths, read, changed, policy = snapshot(args.base, args.head, args.evidence)
    suggested = recommendations(paths, policy)
    if args.inventory:
        print(json.dumps(dict(changedPaths=sorted(paths), changeSetSha256=impact.digest(paths),
                              reviewCandidates=suggested), ensure_ascii=False, indent=2))
        return
    if event:
        record = impact.load(read(RECORD)) if changed else None
        simplified = check_event(event, paths, changed, record)
        if simplified:
            print(simplified, args.head, impact.digest(paths))
            return
    else:
        impact.require(changed, 'missing current evidence')
        record = impact.load(read(args.evidence))
    impact.validate(record, paths, read)
    reviewed = {p for e in record['entries'] for p in e['reviewedDocuments']}
    impact.require(not set(suggested) - reviewed, 'review mapped documents: ' + str(sorted(set(suggested) - reviewed)))
    print('PASS Documentation Impact', args.head, len(paths), record['changeSetSha256'])


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit('Documentation Impact: ' + str(error))
