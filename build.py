"""Build portable index.html from metadata and Markdown. Python standard library only."""
import json, re
from pathlib import Path
root = Path(__file__).resolve().parent
data = json.loads((root / 'index.json').read_text(encoding='utf-8'))
notes = {}
for item in data['documents']:
    name = item['file']
    if not re.fullmatch(r'[a-z0-9-]+\\.md', name):
        raise ValueError(name)
    notes[name] = (root / name).read_text(encoding='utf-8')
for item in data['subjects']:
    headings = [re.sub(r'[^a-z0-9 -]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#{1,6} (.+)$', notes[item['file']], re.M)]
    if item['anchor'] not in headings:
        raise ValueError(item)
def safe(value):
    return json.dumps(value, ensure_ascii=True).replace('<', '\\u003c')
template = (root / 'template.html').read_text(encoding='utf-8')
output = template.replace('/*INDEX_DATA*/null', safe(data), 1).replace('/*NOTE_DATA*/null', safe(notes), 1)
(root / 'index.html').write_text(output, encoding='utf-8')
print(f"Built {len(notes)} documents and {len(data['subjects'])} subjects")
