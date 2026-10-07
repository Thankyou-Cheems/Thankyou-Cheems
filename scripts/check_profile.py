#!/usr/bin/env python3
"""Offline structural, asset-safety and deterministic-generation checks."""
import hashlib, re, subprocess, sys
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
paths=[ROOT/'README.md',*sorted((ROOT/'assets').glob('*.svg'))]
before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
subprocess.run([sys.executable,str(ROOT/'scripts/generate_profile.py')],check=True)
assert before=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}, 'Generated files differ'
for p in paths[1:]:
    doc=ET.parse(p)
    for el in doc.iter():
        assert el.tag.split('}')[-1] not in ['script','foreignObject','animate','animateTransform']
        for key,value in el.attrib.items():
            assert not key.lower().startswith('on')
            if key.endswith('href'): assert value.startswith(('data:image/jpeg;base64,','data:image/png;base64,'))
    assert doc.getroot().find('{http://www.w3.org/2000/svg}title') is not None
    assert p.stat().st_size<350000
s=(ROOT/'README.md').read_text()
for rel in re.findall(r'(?:src|srcset)="\./([^"]+)"',s): assert (ROOT/rel).is_file(),rel
assert 'Incoming M.S. in AI, Columbia University — Spring 2027' in s
assert s.index('not affiliated')<s.index('sigua-light.svg')
assert 'gastownhall/beads' in s and 'steveyegge/beads' not in s
assert len(paths)==17
assert len(re.findall('— merged',s))==3 and len(re.findall('— open',s))==1
assert all(x not in s for x in ['komarev.com','shields.io','typing-svg','token','cost','DAU'])
print('PASS: 16 safe SVGs, README paths, content constraints, dated PR states, deterministic generation.')
