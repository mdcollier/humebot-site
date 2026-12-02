"""HumeBot's research architecture, as a current explanatory diagram (website revision, December 2026). It keeps the
overall structure, palette and typography of the diagram published in November 2026 (tools/harness_diagram.py, whose
output in assets/diagram/ is preserved unchanged as a historical record) and makes the corrections the faculty asked for:
the input is a philosophical question, not a student interaction; the evidence is the controlled Hume corpus
(Enquiry I-IX, 1777 edition); the gate is textual verification, not validation of the interpretation; the output is a
research explanation with verified quotations and citations, distinguished from its intended presentation in the
Reading Desk; and the instructor's arrow is course guidance and authorized evidence inspection, not general access to
students' private exchanges. Emits two inline SVG fragments (landscape and portrait).

    python3 harness_diagram_current.py OUT_DIR
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from harness_diagram import STYLE, defs, text, pill, stage, book, seal, frame  # noqa: E402

STYLE2 = STYLE + """
  .dash {{ fill: none; stroke-width: 2.5; stroke-dasharray: 8 6; }}
  .mask {{ fill: var(--paper, #fcfbf8); }}
""".replace('{{', '{').replace('}}', '}')
CLASSES = ('paper', 'panel', 'ink', 'muted', 'acc-s', 'acc-f', 'gold-s', 'gold-f', 'rule-s', 'serif', 't-title', 't-label', 't-stage',
           't-small', 't-rule', 'flow-thin', 'flow', 'govern', 'frame-in', 'frame', 'dash', 'mask')

TITLE = "HumeBot's research architecture: an AI model inside a normative harness"
DESC = ("A philosophical question enters HumeBot's normative harness. Inside, the AI model analyzes the question, selects "
        "evidence and explains; the controlled Hume corpus (Enquiry I to IX, 1777 edition) supplies the evidence to the "
        "selection stage only; the software rules of the harness govern the evidence, the citations, the structure of the "
        "response and its verification. The answer leaves the harness only through textual verification of its quotations "
        "and citations, which does not validate the interpretation. The result is a research explanation with verified "
        "quotations and citations. A dashed arrow leads to its intended presentation in the Reading Desk, Hume's text beside "
        "the explanation; no answering system has been qualified for student use. The instructor's dashed arrow ends at the "
        "harness boundary: course guidance and authorized inspection of the evidence behind an answer, not an input to the "
        "model and not general access to students' private exchanges.")


def box(x, y, w, h, title, lines, dashed=False):
    cls = 'dash acc-s' if dashed else 'paper acc-s'
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="{cls}" stroke-width="2.5"/>',
           text(x + w / 2, y + 32, title, 'serif t-label ink')]
    for i, ln in enumerate(lines):
        out.append(text(x + w / 2, y + 56 + 19 * i, ln, 't-small muted'))
    return '\n'.join(out)


def landscape():
    W, H = 1100, 540
    fx, fy, fw, fh = 290, 110, 520, 400
    cy = fy + 160
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="hc-title hc-desc">',
             f'<title id="hc-title">{TITLE}</title>', f'<desc id="hc-desc">{DESC}</desc>',
             defs('-c').replace(STYLE, STYLE2),
             pill(16, cy - 36, 236, 72, 'Philosophical question'),
             f'<path d="M254 {cy} L{fx-4} {cy}" class="flow acc-s"/>',
             frame(fx, fy, fw, fh),
             text(fx + 24, fy + 40, "HumeBot's normative harness", 'serif t-title ink', 'start'),
             text(fx + fw / 2, fy + fh - 20, 'software rules: evidence · citations · structure · verification', 't-rule muted'),
             stage(fx + 100, cy, 40, 'Analyze', 1, label_dy=-58), f'<path d="M{fx+144} {cy} L{fx+216} {cy}" class="flow-thin acc-s"/>',
             stage(fx + 260, cy, 40, 'Select evidence', 2, label_dy=-58), f'<path d="M{fx+304} {cy} L{fx+376} {cy}" class="flow-thin acc-s"/>',
             stage(fx + 420, cy, 40, 'Explain', 3, label_dy=-58),
             book(fx + 140, fy + fh - 126, 240, 72, 'Controlled Hume corpus', 'Enquiry I–IX · 1777 edition'),
             f'<path d="M{fx+260} {fy+fh-128} L{fx+260} {cy+46}" class="flow-thin gold-s" marker-end="url(#head-gold-c)"/>',
             f'<path d="M{fx+462} {cy} L{fx+fw-28} {cy}" class="flow-thin acc-s"/>',
             seal(fx + fw, cy),
             text(fx + fw + 12, cy + 50, 'Textual verification', 't-small muted', 'start'),
             f'<path d="M{fx+fw+26} {cy} L{fx+fw+76} {cy}" class="flow acc-s"/>',
             box(fx + fw + 80, cy - 74, 206, 100, 'Research explanation', ['verified quotations', 'and citations']),
             f'<path d="M{fx+fw+183} {cy+28} L{fx+fw+183} {cy+86}" class="dash acc-s" marker-end="url(#head-c)"/>',
             box(fx + fw + 80, cy + 90, 206, 128, 'Reading Desk', ['intended presentation:', "Hume's text beside", 'the explanation'], dashed=True),
             pill(fx + 110, 12, 190, 56, 'Instructor'),
             f'<path d="M{fx+205} 70 L{fx+205} {fy-4}" class="govern gold-s"/>',
             text(fx + 222, 94, 'Course guidance · authorized evidence inspection', 't-small muted', 'start'),
             '</svg>']
    return '\n'.join(parts)


def portrait():
    W, H = 640, 1130
    fx, fy, fw, fh = 40, 170, 560, 560
    sx = fx + 110
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="hcp-title hcp-desc">',
             f'<title id="hcp-title">{TITLE}</title>', f'<desc id="hcp-desc">{DESC}</desc>',
             defs('-cp').replace(STYLE, STYLE2),
             pill(30, 30, 262, 72, 'Philosophical question'),
             f'<path d="M160 104 L160 {fy-4}" class="flow acc-s"/>',
             pill(400, 38, 190, 56, 'Instructor'),
             f'<path d="M495 96 L495 {fy-4}" class="govern gold-s"/>',
             text(482, 124, 'Course guidance ·', 't-small muted', 'end'),
             text(482, 142, 'authorized evidence inspection', 't-small muted', 'end'),
             frame(fx, fy, fw, fh),
             text(fx + 24, fy + 40, "HumeBot's normative harness", 'serif t-title ink', 'start'),
             text(fx + fw / 2, fy + fh - 60, 'software rules: evidence · citations', 't-rule muted'),
             text(fx + fw / 2, fy + fh - 40, 'structure · verification', 't-rule muted'),
             stage(sx, fy + 130, 42, '', 1, label_dy=0), text(sx + 64, fy + 136, 'Analyze', 't-stage ink', 'start'),
             f'<path d="M{sx} {fy+176} L{sx} {fy+234}" class="flow-thin acc-s"/>',
             stage(sx, fy + 280, 42, '', 2, label_dy=0), text(sx + 64, fy + 286, 'Select evidence', 't-stage ink', 'start'),
             f'<path d="M{sx} {fy+326} L{sx} {fy+384}" class="flow-thin acc-s"/>',
             stage(sx, fy + 430, 42, '', 3, label_dy=0), text(sx + 64, fy + 436, 'Explain', 't-stage ink', 'start'),
             book(fx + 300, fy + 350, 240, 80, 'Controlled Hume corpus', 'Enquiry I–IX · 1777 edition'),
             f'<path d="M{fx+300} {fy+380} L{sx+40} {fy+318}" class="flow-thin gold-s" marker-end="url(#head-gold-cp)"/>',
             f'<path d="M{sx} {fy+476} L{sx} {fy+fh-30}" class="flow-thin acc-s"/>',
             seal(sx, fy + fh),
             text(sx + 40, fy + fh + 26, 'Textual verification', 't-small muted', 'start'),
             f'<path d="M{sx} {fy+fh+28} L{sx} {fy+fh+72}" class="flow acc-s"/>',
             box(40, fy + fh + 76, 560, 92, 'Research explanation', ['verified quotations and citations']),
             f'<path d="M320 {fy+fh+170} L320 {fy+fh+222}" class="dash acc-s" marker-end="url(#head-cp)"/>',
             box(40, fy + fh + 226, 560, 120, 'Reading Desk', ['intended presentation:', "Hume's text beside the explanation"], dashed=True),
             '</svg>']
    return '\n'.join(parts)


def finish(svg, k):
    """As tools/harness_diagram.py: marker references on the solid and governing paths, then class names namespaced to
    hbd- (the same namespace and style rules as the original, so the inline figure follows the page's colour schemes)."""
    svg = re.sub(r'class="(flow(?:-thin)? acc-s)"/>', rf'class="\1" marker-end="url(#head{k})"/>', svg)
    svg = re.sub(r'class="govern gold-s"/>', rf'class="govern gold-s" marker-end="url(#head-gold{k})"/>', svg)

    def ns(m):
        return 'class="' + ' '.join('hbd-' + c for c in m.group(1).split()) + '"'
    svg = re.sub(r'class="([^"]+)"', ns, svg)
    for c in sorted(CLASSES, key=len, reverse=True):
        svg = re.sub(rf'(?<![\w-])\.{re.escape(c)}(?![\w-])', f'.hbd-{c}', svg)
    return svg


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    (out / 'harness-current-landscape.svg').write_text(finish(landscape(), '-c'), encoding='utf-8')
    (out / 'harness-current-portrait.svg').write_text(finish(portrait(), '-cp'), encoding='utf-8')
    print('wrote', out / 'harness-current-landscape.svg', out / 'harness-current-portrait.svg')


if __name__ == '__main__':
    main()
