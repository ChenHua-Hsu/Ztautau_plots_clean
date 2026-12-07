"""Build the figure website of this repository (GitHub Pages; run by .github/workflows/pages.yml).

  python site/build.py [OUT]        # default OUT = _site

Pages:
  index.html                         repository README + one card per version folder (calibration/<YYYY-MM-DD>_<tag>/)
  calibration/<version>/index.html   figure gallery, one section per sub-folder; captions from the version README tables
                                     (`name` | content); every figure links its svg, pdf and npz; the README itself below
Every file of calibration/ is copied unchanged, so the links in the READMEs and the downloads work as in the repository.
Needs the `markdown` package only.
"""
import html, re, shutil, sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / '_site'
CSS = (Path(__file__).parent / 'style.css').read_text()
JS = (Path(__file__).parent / 'gallery.js').read_text()
MD = ['tables', 'fenced_code', 'toc']


def md(text):
    return markdown.markdown(text, extensions=MD)


def page(title, body, depth):
    up = '../' * depth
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head>
<body><header class="top"><a class="home" href="{up}index.html">Ztautau plots</a><span class="crumb">{html.escape(title)}</span></header>
<main>{body}</main><script>{JS}</script></body></html>"""


def captions(readme):
    """`name` -> content from the README tables; names with <...> placeholders become patterns."""
    exact, pattern = {}, []
    for line in readme.splitlines():
        m = re.match(r'\|\s*`([^`]+)`\s*\|\s*(.+?)\s*\|\s*$', line)
        if not m: continue
        name, text = m.group(1), md(m.group(2).replace('\\|', '|'))
        text = re.sub(r'^<p>|</p>$', '', text.strip())
        if re.search(r'[<*{]', name):
            parts = re.split(r'(<[^>]+>|\*|\{[^}]*\})', name)
            rx = ''.join('.+' if q.startswith('<') else '.*' if q == '*' else
                         '(' + '|'.join(map(re.escape, q[1:-1].split(','))) + ')' if q.startswith('{') else re.escape(q) for q in parts)
            pattern.append((re.compile('^' + rx + '$'), text))
        else:
            exact[name] = text
    return exact, pattern


def caption(name, caps):
    exact, pattern = caps
    if name in exact: return exact[name]
    for rx, text in pattern:
        if rx.match(name): return text
    return ''


def folder_notes(readme):
    """`folder/`: description, from README headings such as  ### `constants/`: the constants with their errors."""
    out = {}
    for line in readme.splitlines():
        m = re.match(r'#+\s*`([^`]+?)/?`\s*:?\s*(.*)$', line)
        if m: out[m.group(1).strip('/')] = m.group(2).strip()
    return out


def first_paragraph(readme):
    for block in readme.split('\n\n'):
        b = block.strip()
        if b and not b.startswith('#'): return md(b)
    return ''


def figure_card(rel, stem, files, cap):
    """rel: folder relative to the version page; files: extensions present for this stem."""
    p = f'{rel}/{stem}' if rel else stem
    links = ' '.join(f'<a href="{p}.{e}" download>{e}</a>' if e == 'npz' else f'<a href="{p}.{e}" target="_blank">{e}</a>'
                     for e in ('svg', 'pdf', 'npz') if e in files)
    img = (f'<a class="thumb" href="{p}.svg" target="_blank"><img loading="lazy" src="{p}.svg" alt="{html.escape(stem)}"></a>'
           if 'svg' in files else '<div class="thumb nofig">no svg</div>')
    return (f'<figure class="card" data-key="{html.escape((stem + " " + re.sub("<[^>]+>", " ", cap)).lower())}">{img}'
            f'<figcaption><code>{html.escape(stem)}</code>{"<span>" + cap + "</span>" if cap else ""}<nav>{links}</nav></figcaption></figure>')


def version_page(vdir):
    readme_path = vdir / 'README.md'
    readme = readme_path.read_text() if readme_path.exists() else ''
    caps = captions(readme); notes = folder_notes(readme)
    sections, nfig = [], 0
    dirs = [vdir] + sorted(p for p in vdir.rglob('*') if p.is_dir())
    for d in dirs:
        stems = {}
        for f in d.iterdir():
            if f.is_file() and f.suffix in ('.svg', '.pdf', '.npz'):
                stems.setdefault(f.stem, set()).add(f.suffix[1:])
        figs = {s: e for s, e in stems.items() if e & {'svg', 'pdf'}}
        other = sorted(f for f in d.iterdir() if f.is_file() and f.suffix not in ('.svg', '.pdf', '.npz') and f.name != 'README.md')
        if not figs and not other: continue
        rel = d.relative_to(vdir).as_posix() if d != vdir else ''
        title = f'{rel}/' if rel else 'top level'
        cards = ''.join(figure_card(rel, s, figs[s], caption(s, caps)) for s in sorted(figs))
        nfig += len(figs)
        files = ''
        if other:
            files = '<details class="files"><summary>other files ({})</summary><ul>{}</ul></details>'.format(
                len(other), ''.join(f'<li><a href="{(rel + "/") if rel else ""}{f.name}">{html.escape(f.name)}</a></li>' for f in other))
        note = notes.get(rel) or notes.get(rel.split('/')[0] if rel else '', '') if rel else ''
        note = f'<p class="note">{re.sub(r"^<p>|</p>$", "", md(note).strip())}</p>' if note else ''
        sections.append((rel, f'<section id="{html.escape(rel or "top")}"><h2>{html.escape(title)}'
                              f'<span class="count">{len(figs)} figures</span></h2>{note}{files}<div class="grid">{cards}</div></section>'))
    toc = ''.join(f'<a href="#{html.escape(r or "top")}">{html.escape(r or "top level")}</a>' for r, s in sections if 'class="card"' in s)
    body = (f'<h1>{html.escape(vdir.name)}</h1><div class="intro">{first_paragraph(readme)}</div>'
            f'<div class="tools"><input id="filter" type="search" placeholder="filter figures by name or caption"><span id="shown"></span></div>'
            f'<nav class="toc">{toc}<a href="#readme">README</a></nav>'
            + ''.join(s for _, s in sections)
            + f'<section id="readme" class="readme"><h2>README</h2>{md(readme)}</section>')
    (OUT / vdir.relative_to(ROOT) / 'index.html').write_text(page(vdir.name, body, len(vdir.relative_to(ROOT).parts)))
    return nfig, readme


def main():
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(ROOT / 'calibration', OUT / 'calibration')
    cards = []
    versions = sorted((p for p in (ROOT / 'calibration').iterdir() if p.is_dir()), reverse=True)
    for v in versions:
        nfig, readme = version_page(v)
        head = next((l[2:].strip() for l in readme.splitlines() if l.startswith('# ')), v.name)
        cards.append(f'<a class="vcard" href="calibration/{v.name}/index.html"><h3>{html.escape(v.name)}</h3>'
                     f'<p class="vtitle">{html.escape(head)}</p><p class="count">{nfig} figures</p></a>')
    top = (ROOT / 'README.md').read_text()
    body = (f'<h1>Ztautau plots</h1><h2>Figure sets</h2><div class="vgrid">{"".join(cards)}</div>'
            f'<section class="readme">{md(top)}</section>')
    (OUT / 'index.html').write_text(page('Ztautau plots', body, 0))
    (OUT / '.nojekyll').write_text('')
    print(f'site written to {OUT}: {len(versions)} figure sets')


if __name__ == '__main__':
    main()
