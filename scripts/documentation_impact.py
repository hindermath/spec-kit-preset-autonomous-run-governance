"""Documentation impact 1.2. Pure validation, no subprocesses or shell evaluation."""
import datetime
import hashlib
import json
import posixpath
import re
from urllib.parse import unquote


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def load(data):
    def unique(items):
        result = {}
        for key, value in items:
            require(key not in result, 'duplicate JSON key')
            result[key] = value
        return result
    return json.loads(data, object_pairs_hook=unique)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(paths):
    rows = [[p, None if a is None else sha(a), None if b is None else sha(b)]
            for p, (a, b) in sorted(paths.items())]
    return sha(json.dumps(rows, ensure_ascii=False, separators=(',', ':')).encode())


def text(value):
    return isinstance(value, str) and bool(value.strip())


def path(value):
    require(text(value) and not re.search(r'[\\:\x00-\x1f]', value) and
            not {'', '.', '..'}.intersection(value.split('/')), 'unsafe repository path')
    return value


def strings(entry, key, *, empty=False):
    values = entry.get(key)
    require(isinstance(values, list) and (empty or values) and
            all(text(v) for v in values) and len(set(values)) == len(values), key)
    return values


def markdown(name, data, read):
    # Resolve relative files, images and reference definitions against the same snapshot.
    source = re.sub(r'(?ms)^ {0,3}(\x60{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1\s*$',
                    '', data.decode('utf-8-sig'))
    source = re.sub(r'\x60[^\x60\n]*\x60', '', source)
    for match in re.finditer(r'(?m)(?:\]\(|^ {0,3}\[[^\]\n]+\]:)\s*', source):
        start = match.end()
        if source.startswith('<', start):
            end = source.find('>', start)
            require(end >= 0, 'unfinished link')
            link = source[start + 1:end]
        else:
            end, depth = start, 0
            while end < len(source) and not source[end].isspace():
                char = source[end]
                if char == ')' and depth == 0:
                    break
                depth += (char == '(') - (char == ')')
                end += 1
            link = source[start:end]
        raw = link.split('#')[0].split('?')[0]
        if not raw or raw.startswith('/') or re.match(r'[A-Za-z][\w+.-]*:', raw):
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(raw, errors='strict')))
        if target != '.':
            target = path(target)
            if not getattr(read, 'directory', lambda p: False)(target):
                require(not raw.endswith('/'), 'missing directory: ' + target)
                read(target)


def validate(record, paths, read):
    """Validate a parsed record against a trusted delta and a confined file reader."""
    require(isinstance(record, dict) and record.get('schemaVersion') == '1.2'
            and text(record.get('feature')), 'current documentation impact 1.2 required')
    require(paths and record.get('changedPaths') == sorted(paths) and
            record.get('changeSetSha256') == digest(paths), 'stale change set')
    entries = record.get('entries')
    require(isinstance(entries, list) and entries, 'no impact decisions')
    covered, seen = set(), set()
    owners, sources, changed_docs = {}, set(), set()
    for entry in entries:
        require(isinstance(entry, dict), 'invalid entry')
        identity = entry.get('changeId')
        require(text(identity) and re.fullmatch(r'CHG[0-9]{3,}', identity)
                and identity not in seen, 'invalid or duplicate changeId')
        seen.add(identity)
        fields = ('scope rationale owner navigationImpact documentClass languageStrategy '
                  'platformAndExampleProof distributionClass risk reevaluationTrigger '
                  'planningReview finalReview exampleVerification languageParity').split()
        for key in fields:
            require(text(entry.get(key)), identity + ' missing ' + key)
        require(type(entry.get('homeSyncRequired')) is bool, 'homeSyncRequired')
        for key in ('audiences', 'readerPaths', 'validationResults'):
            strings(entry, key)
        require(all(re.match(r'^PASS(?:\b|:)', value) for value in entry['validationResults']),
                'each completed check must start with PASS')
        critical = entry.get('criticality')
        require(critical in ('Normal', 'Usage', 'BreakingChange', 'Security'), 'criticality')
        subset = (set(strings(entry, 'changedPaths')) if len(entries) > 1 or 'changedPaths' in entry
                  else set(paths))
        require(subset <= paths.keys(), 'unknown change paths')
        covered.update(map(path, subset))
        for key in ('canonicalSource', 'evidence'):
            require(isinstance(read(path(entry.get(key))), bytes), key)
        reviewed = set(strings(entry, 'reviewedDocuments'))
        affected = set(strings(entry, 'affectedDocuments', empty=True))
        docs = set(strings(entry, 'documents', empty=True))
        partners = set(strings(entry, 'languagePartners', empty=True))
        require(affected | docs | partners <= reviewed, 'unreviewed documentation')
        for name in sorted(reviewed):
            path(name)
            if name in paths and paths[name][1] is None:
                require(name in affected, 'unreviewed deletion')
                continue
            data = read(name)
            require(isinstance(data, bytes), 'not a document')
            if name.lower().endswith(('.md', '.markdown')):
                markdown(name, data, read)
        examples = entry.get('exampleChecks', [])
        require(isinstance(examples, list), 'expected example checks')
        for example in examples:
            name = path(example['document'])
            require(name in reviewed, 'review the example document')
            doc = read(name).decode('utf-8-sig')
            require(all(t in doc for t in strings(example, 'contains')), 'stale example in ' + name)
            folder = example['workingDirectory']
            prefix = '' if folder == '.' else path(folder) + '/'
            read(prefix + path(example['file']))
        decision = entry.get('decision')
        changed_docs.update(reviewed.intersection(paths))
        for name in affected:
            require(name not in owners, 'duplicate documentation owner: ' + name)
            owners[name] = decision
        if decision == 'NoUpdateRequired':
            require(not docs and not affected, 'unresolved impact')
        elif decision in ('UpdateRequired', 'GeneratedUpdate'):
            require(docs and affected == docs and docs <= subset, 'documents not in this change')
            if decision == 'GeneratedUpdate':
                gen = entry.get('generatedSource')
                require(isinstance(gen, dict) and text(gen.get('renderer')), 'missing renderer')
                source = path(gen.get('path'))
                require(source not in docs, 'output cannot be its own source')
                sources.add(source)
                read(source)
                require(gen.get('outputs') == {p: sha(read(p)) for p in docs}, 'stale generated output')
        elif decision == 'FollowUp':
            require(text(entry.get('scopeReason')) and entry['risk'] != 'N/A', 'scope or risk')
            due = entry.get('dueDate')
            require(text(due) and datetime.date.fromisoformat(due) >=
                    datetime.datetime.now(datetime.timezone.utc).date(), 'expired follow-up')
            if critical != 'Normal':
                require(read(path(entry.get('acceptedRiskEvidence'))).strip(), 'risk evidence')
        else:
            raise ValueError('unknown documentation decision')
    for source in sources.intersection(paths):
        require(owners.get(source) == 'UpdateRequired', 'unassigned source: ' + source)
    require(changed_docs <= owners.keys(), 'changed document lacks a decision')
    require(covered == paths.keys(), 'unassigned changes')
    return True
