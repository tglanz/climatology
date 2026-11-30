#!/usr/bin/env python3
"""Assemble the shared Markdown chapters and render the mathematical guide."""
from pathlib import Path
import argparse
import re
import subprocess
import hashlib
import json
from sync_book import sync

ROOT = Path(__file__).resolve().parent
CHAPTERS = sorted((ROOT / 'chapters').glob('*.md'))
SOURCE = ROOT / 'mathematical-prerequisites.md'


def assemble(check=False):
    chapters = [p.read_text() for p in CHAPTERS]
    toc = ['<nav aria-label="Contents">', '<ul>']
    for text in chapters:
        title, anchor = re.match(r'# (.*?) \{#(.*?)\}', text).groups()
        toc.append(f'<li><a href="#{anchor}">{title}</a></li>')
    toc += ['<li><a href="#references">References</a></li>', '</ul>', '</nav>']
    metadata = '''---
title: "Mathematical prerequisites"
subtitle: "Mathematics for the barotropic vorticity equation and stochastic stirring"
date: "30 November 2026"
lang: en-US
documentclass: report
classoption: [oneside, openany]
fontsize: 11pt
papersize: a4
geometry: [left=23mm, right=23mm, top=26mm, bottom=24mm]
mainfont: texgyrepagella-regular.otf
mainfontoptions: [BoldFont=texgyrepagella-bold.otf, ItalicFont=texgyrepagella-italic.otf, BoldItalicFont=texgyrepagella-bolditalic.otf]
mathfont: texgyrepagella-math.otf
monofont: texgyrecursor-regular.otf
colorlinks: true
linkcolor: MidnightBlue
urlcolor: MidnightBlue
citecolor: MidnightBlue
toc-depth: 2
numbersections: true
bibliography: ../../book/references.bib
link-citations: true
header-includes:
  - \\usepackage[dvipsnames]{xcolor}
---

'''
    references = '\n# References {.unnumbered #references}\n\n::: {#refs}\n:::\n'
    assembled = (metadata + '\n'.join(toc) + '\n\n' +
                      (ROOT / 'preface.md').read_text() + '\n' +
                      '\n'.join(chapters) + '\n' +
                      (ROOT / 'repository-map.md').read_text() + references)
    if check:
        assert SOURCE.read_text() == assembled, 'Assembled Markdown is out of sync'
    else:
        SOURCE.write_text(assembled)
    return SOURCE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-only', action='store_true')
    parser.add_argument('--sync-book', action='store_true', help='Synchronize general mathematical chapters without building PDF')
    parser.add_argument('--check', action='store_true', help='Check source structure and book parity without writing')
    args = parser.parse_args()
    if args.check:
        for path in CHAPTERS:
            text = path.read_text()
            assert text.isascii(), path
            assert text.count('$$') % 2 == 0, path
            assert '\u2014' not in text, path
            assert '## Chapter summary' in text, path
            object_numbers = re.findall(r'^\*\*(?:Definition|Assumption|Model|Law|Postulate|Result|Example|Counterexample|Remark) (\d+\.\d+) - ', text, re.M)
            chapter_number = int(path.name[:2])
            numbers = [tuple(map(int, x.split('.'))) for x in object_numbers]
            assert numbers == sorted(set(numbers)), (path, 'Object identifiers')
            assert all(c == chapter_number for c, _ in numbers), path
            assert not re.search(r'\.tb-(?:proof|exercise)|\*\*(?:Proof|Derivation|Solution)', text), path
            assert not re.search(r'instructor|answer key|omitted proof|proof is not', text, re.I), path
            for heading, body in re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', text, re.M | re.S):
                if heading != 'Chapter summary':
                    first = body.strip().split('\n\n',1)[0]
                    assert not first.startswith((':::', '**Definition', '**Result')), (path,heading)
        tags = re.findall(r'\\tag\{([^}]+)\}', '\n'.join(p.read_text() for p in CHAPTERS))
        assert len(tags) == len(set(tags)), 'Duplicate equation tags'
        for path in CHAPTERS:
            chapter_number = int(path.name[:2])
            actual = [tuple(map(int, x.split('.'))) for x in re.findall(r'\\tag\{([^}]+)\}', path.read_text())]
            assert actual == sorted(set(actual)), (path, 'Equation identifiers')
            assert all(c == chapter_number for c, _ in actual), path
        student = '\n'.join(p.read_text() for p in CHAPTERS)
        prose = re.sub(r'\[@[^\]]+\]', '', student)
        references = re.findall(r'\((\d+\.\d+)\)', prose)
        assert set(references) <= set(tags), ('Dangling equation references', set(references)-set(tags))
        key = (ROOT/'instructor-solutions.md').read_text()
        prompts = re.findall(r'^\*\*Exercise (\d+\.\d+) - ', key, re.M)
        answers = re.findall(r'^\*\*Solution to Exercise (\d+\.\d+) - ', key, re.M)
        assert len(prompts) == len(set(prompts)) and set(prompts) == set(answers), 'Exercise/key mismatch'
        sync(check=True)
        assemble(check=True)
        print(f'Checked {len(CHAPTERS)} chapters, {len(tags)} unique ordered equations, and book source parity.')
        return
    source = assemble()
    if args.sync_book:
        sync()
        return
    if not args.source_only:
        tex = ROOT / '.build' / 'guide.tex'
        tex.parent.mkdir(exist_ok=True)
        pdf_input = re.sub(r'<nav.*?</nav>', '', source.read_text(), flags=re.S)
        subprocess.run(['pandoc', '-', '--from=markdown', '--standalone', '--citeproc',
                        '--number-sections', '--toc', '--top-level-division=chapter',
                        '--include-in-header=header.tex', '--lua-filter=headers.lua', '--lua-filter=objects.lua', '--to=latex',
                        '--output=' + str(tex)], cwd=ROOT, check=True, input=pdf_input, text=True)
        tex.write_text(tex.read_text().replace(r'\maketitle', r'\maketitle' + '\n' + r'\setcounter{page}{2}'))
        for _ in range(3):
            subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                            '-output-directory=' + str(tex.parent), str(tex)],
                           cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        log = tex.with_suffix('.log').read_text()
        if 'Overfull' in log or 'Missing character' in log:
            raise SystemExit('PDF layout or glyph defect; inspect .build/guide.log')
        (ROOT / 'mathematical-prerequisites.pdf').write_bytes(
            tex.with_suffix('.pdf').read_bytes())
        repo = ROOT.parents[1]
        inputs = [SOURCE, ROOT/'header.tex', ROOT/'headers.lua', ROOT/'objects.lua', Path(__file__), repo/'book/references.bib']
        evidence = [repo/'papers'/name for name in (
            'methods-of-mathemacial-for-physicists.pdf',
            'atmospheric-and-oceanic-fluid-dymamics.pdf', 'vallis-etal-2024.pdf')]
        digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
        record = {'date': '2026-11-30',
                  'input_sha256': {str(p.relative_to(repo)): digest(p) for p in inputs},
                  'evidence_sha256': {str(p.relative_to(repo)): digest(p) for p in evidence},
                  'pdf_sha256': digest(ROOT/'mathematical-prerequisites.pdf'),
                  'repository_revision_at_build': subprocess.check_output(['git','rev-parse','HEAD'], cwd=repo, text=True).strip(),
                  'pandoc': subprocess.check_output(['pandoc','--version'], text=True).splitlines()[0],
                  'engine': 'XeLaTeX; three passes; report; A4; 11pt',
                  'book_equations': 'M prefix on equations and objects; physical companion owns fluid sequence; operators are a standalone book extension',
                  'editorial_skill': '/Users/tal.glanzman/own/dotfiles/agent/skills/tg-make-textbook/SKILL.md',
                  'student_edition': True,
                  'teaching_objects': len(re.findall(r'^\*\*(?:Definition|Assumption|Model|Law|Postulate|Result|Example|Counterexample|Remark) \d+\.\d+ - ', source.read_text(), re.M)),
                  'exercises': len(re.findall(r'^\*\*Exercise \d+\.\d+ - ', source.read_text(), re.M)),
                  'instructor_key_sha256': digest(ROOT/'instructor-solutions.md'),
                  'skill_sha256': digest(Path('/Users/tal.glanzman/own/dotfiles/agent/skills/tg-make-textbook/SKILL.md'))}
        (ROOT/'build-record.json').write_text(json.dumps(record, indent=2)+'\n')
        print(ROOT / 'mathematical-prerequisites.pdf')


if __name__ == '__main__':
    main()
