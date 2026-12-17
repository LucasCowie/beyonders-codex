"""Parse the LOTMCraft mod-wiki markdown export into app/data.js. Usage: python build_data.py <wiki_dir> <out.js>"""
import re, sys, json, glob, os

def clean(s):
    s = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', s)      # [[target|label]]
    s = re.sub(r'\[\[([^\]]*)\]\]', r'\1', s)
    return s.replace('**', '').replace('*', '').strip()

def parse(path):
    text = open(path, encoding='utf8').read()
    name = re.search(r'^# (.+?) Pathway', text, re.M).group(1)
    p = {'name': name, 'source': (re.search(r'^source: "(.+)"', text, re.M) or [None, ''])[1], 'spirituality': {}, 'main': [], 'sequences': []}
    m = re.search(r'\*\*Spirituality:\*\*(.+)', text)
    if m:
        for n, v in re.findall(r'Sequence (\d):\s*([^;]+)', m.group(1)):
            p['spirituality'][n] = v.strip()
    m = re.search(r'\*\*Main Abilities:\*\*(.+)', text)
    if m: p['main'] = [clean(x) for x in m.group(1).split(';') if x.strip()]
    seq = kind = item = None
    for line in text.splitlines():
        h = re.match(r'##+ Sequence (\d)\s*:?\s*(.*)', line)
        if h:
            seq = {'n': int(h.group(1)), 'name': clean(h.group(2)).lstrip(': ').strip(), 'passives': [], 'abilities': []}
            p['sequences'].append(seq); kind = 'abilities'; item = None; continue
        if seq is None: continue
        if re.match(r'##? ', line): seq = None; continue          # left the sequence sections
        k = re.match(r'\**\s*(Passives?|Abilities|Ability)\s*:?\**\s*$', line.strip(), re.I)
        if k: kind = 'passives' if k.group(1).lower().startswith('pass') else 'abilities'; continue
        b = re.match(r'(\s*)[-*] (.+)', line)
        if not b: continue
        body = clean(b.group(2))
        if len(b.group(1)) == 0 or item is None:
            nm, _, desc = body.partition(':')
            item = {'name': nm.strip(), 'desc': desc.strip(), 'notes': []}
            seq[kind].append(item)
        else:
            item['notes'].append(body)
    p['sequences'].sort(key=lambda s: -s['n'])
    return p

if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    paths = [parse(f) for f in sorted(glob.glob(os.path.join(src, '* Pathway (Mod).md')))]
    paths = [p for p in paths if p['sequences']]
    assert paths and all(p['sequences'][0]['n'] >= p['sequences'][-1]['n'] for p in paths), 'parse produced nothing usable'
    open(out, 'w', encoding='utf8').write('window.CODEX=' + json.dumps(paths, ensure_ascii=False) + ';')
    for p in paths:
        print(f"{p['name']:20} seqs={len(p['sequences']):2} abilities={sum(len(s['abilities'])+len(s['passives']) for s in p['sequences'])}")
