"""Build both preprints from the Markdown articles after generating the plots."""
import re
from pathlib import Path
from shutil import copyfile
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from urllib.parse import urljoin

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "https://github.com/Softici-cz/the-universe-knowing-itself/blob/main/"


def build(language, source, figure, series, date, label):
    template = (HERE / 'note.tex').read_text()
    text = source.read_text()
    title = text.splitlines()[0].removeprefix('# ')
    for token, value in [('TITLE', title), ('SERIES', series), ('DATE', date), ('NOTE', label)]:
        template = template.replace('@' + token + '@', value)
    text = re.sub(r'!\[[^\]]+\]\([^)]*\.svg\)', 'PLOTHERE', text)
    text = text.replace('<!--page-->', 'PAGEHERE')
    base = BASE + source.relative_to(ROOT).as_posix()
    text = re.sub(r'\]\(([^)]+)\)', lambda m: '](' + urljoin(base, m[1]) + ')', text)
    text = text.replace('/density/)', '/density/README.md)')
    latex = check_output(['pandoc', '-f', 'markdown+tex_math_dollars', '-t', 'latex',
                          '--wrap=none'], input=text, text=True)
    latex = latex.replace('PLOTHERE', r'{\centering\includegraphics[width=\linewidth]{curve.pdf}\par}')
    latex = latex.replace('PAGEHERE', r'\newpage')
    with TemporaryDirectory() as work:
        folder = Path(work)
        copyfile(HERE / figure, folder / 'curve.pdf')
        (folder / 'body.tex').write_text(latex)
        (folder / 'paper.tex').write_text(template)
        for _ in range(2):
            result = run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'paper.tex'],
                         cwd=folder, capture_output=True, text=True)
            if result.returncode:
                raise RuntimeError(result.stdout[-2000:] + result.stderr[-1000:])
        for line in result.stdout.splitlines():
            if any(k in line for k in ('full', 'Missing character', 'Warning', 'Output written')):
                print(language, line)
        copyfile(folder / 'paper.pdf', ROOT / 'research' / f'block-order-{language}.pdf')


if __name__ == '__main__':
    build('cs', HERE / 'studie.md', 'curve.pdf', 'GEOMETRIE A INFORMACE',
          '18. prosince 2026', 'Výzkumná poznámka 27 · v1')
    build('en', ROOT / 'research' / '27-block-order.md', 'curve-en.pdf',
          'GEOMETRY AND INFORMATION', '18 December 2026', 'Research Note 27 · v1')
