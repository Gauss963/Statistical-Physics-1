#!/usr/bin/env python3
"""Check a fresh main.pdf against the sources and the original-edition concordances."""
import re
import csv
from pathlib import Path
from collections import Counter
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]
def check(condition, message):
    if not condition:
        raise ValueError(message)

def load(name):
    with (root/'proof'/f'{name}.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def read(name):
    return (root/name).read_text(encoding='utf-8')

def verify():
    d = fitz.open(root/'main.pdf')
    ns = d.resolve_names()
    check(len(d) == 528, 'Pagination changed. Refresh the proof tables.')
    check([p.number+1 for p in d if not p.get_contents() or not (p.get_text() or p.get_drawings())] == [2,524], 'Blank pages')
    check(not any(p.get_images() for p in d), 'Unexpected raster images')
    toc = d.get_toc()
    sec = [row[1:] for row in toc if row[0] == 2]
    expected = load('sections')
    check(len(sec) == len(expected) == 144, 'Sections')
    for i,(row,(title,page)) in enumerate(zip(expected,sec),1):
        check(row['title'] == title and int(row['pdf']) == page and int(row['section']) == i, f'Section {i}')
    links = [a for p in d for a in p.get_links()]
    check(all(0 <= a.get('page',-1) < len(d) for a in links), 'Broken PDF link')
    idx = [a['nameddest'][9:] for a in links if a.get('nameddest','').startswith('original.')]
    refs = re.findall(r'\\(?:iref\{|hyperlink\{original\.)([^}]+)\}',read('index.tex'))[1:]
    check(len(idx)==676 and Counter(refs)==Counter(idx), 'Index referrals')
    check(read('index.tex').count(r'\entry{') == 394, 'Index entries')
    check([ns[f'original.{i}']['page']+1 for i in range(1,648)] == [int(r['anchor_pdf']) for r in load('pages')[14:661]], 'Original page anchors')
    chapters = ['introduction.tex'] + [f'chapter{i}.tex' for i in range(1,15)]
    src = '\n'.join(read(f) for f in chapters)
    check(list(map(int,re.findall(r'% Source PDF (\d+)',src))) == list(range(15,662)), 'Source page order')
    check(list(map(int,re.findall(r'\\origpage\{(\d+)\}',src))) == list(range(1,648)), 'Folio order')
    check(len(re.findall(r'\\solution\b',src))==64, 'Solutions')
    check(len(re.findall(r'\\problem |\\scshape Problem\}',src))==64, 'Problems')
    tags = re.findall(r'\\tag\{([^}]+)\}',src)
    ams = sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.'))
    eq = load('equations')
    check(len(tags) == len(ams) == len(eq) == 2227, 'Equation count')
    words = [p.get_text('words') for p in d]
    for tag,(_,target),row in zip(tags,ams,eq):
        j = target['page']
        y = d[j].rect.height - target['to'][1]
        check(tag == row['tag'] and j+1==int(row['pdf']),f'Tag {tag}')
        match = [w for w in words[j] if w[4]==f'({tag})' and w[2]>519 and abs(w[1]-y)<14]
        check(len(match)==1, f'Printed tag {tag} on PDF page {j+1}')
    figs = load('figures')
    files = {f.stem for f in (root/'figures').glob('*.tex')}
    names = re.findall(r'\\qedgraph\{([^}]+)\}|\\input\{figures/([^}]+)\}',src+read('publication.tex'))
    check(len(files)==len(figs)==len(names)==145 and files=={a+b for a,b in names}, 'Figure inventory')
    for row in figs:
        name = Path(row['file']).stem
        page = int(row['pdf'])
        check(name in files and r'\begin{tikzpicture}' in read(row['file']), name)
        if name.startswith('fig'):
            check(re.search(r'Fig\.\s*'+str(int(name[3:]))+r'\b',d[page-1].get_text()), name)
        elif name!='imprint':
            check(ns['graph.'+name]['page']+1==page, name)
    print(f'{len(d)} pages, {len(sec)} sections, {len(eq)} printed tags, {len(figs)} TikZ files, {len(links)} links including {len(idx)} index links. OK')

if __name__ == '__main__':
    verify()
