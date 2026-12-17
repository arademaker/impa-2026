"""Gera os gráficos SVG da aula 1 (static/images/chart-*.svg), sem dependências.

Dados (conferir e atualizar antes de regravar):
- Papers with Lean: https://paperswithlean.com/stat/ (por mês de submissão ao arXiv).
- GitHub Innovation Graph: https://github.com/github/innovationgraph,
  data/languages.csv, soma de `num_pushers` de Lean por trimestre, sem a linha
  agregada da UE (iso2_code == "EU"), como no deck do Leo de Moura.

Uso: python3 scripts/charts.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "static" / "images"

# Papers with Lean, consultado em 16/12/2026 (dezembro de 2026 é parcial).
PAPERS_UPDATED = "16/12/2026"
MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
PAPERS_2025 = [16, 25, 12, 12, 25, 15, 18, 14, 22, 29, 26, 26]
PAPERS_2026 = [37, 44, 71, 92, 95, 125, 147, 184, 329, 449, 526, 475]

# GitHub Innovation Graph: desenvolvedores que fizeram push em repositórios
# públicos de Lean, por trimestre (último trimestre publicado: 2026 T2).
GITHUB = [
    ("2023", "T1", 210), ("2023", "T2", 265), ("2023", "T3", 353), ("2023", "T4", 468),
    ("2024", "T1", 513), ("2024", "T2", 513), ("2024", "T3", 582), ("2024", "T4", 787),
    ("2025", "T1", 872), ("2025", "T2", 967), ("2025", "T3", 1505), ("2025", "T4", 2142),
    ("2026", "T1", 3692), ("2026", "T2", 6637),
]

# Linhas de código da Mathlib (mathlib.org/mathlib_stats.html, 16/12/2026):
# Mathlib 3 (gitstats.js) até 2023.0, Mathlib 4 (gitstats4.js) de 2023.5 em
# diante; amostrada a cada semestre, (ano fracionário, linhas).
MATHLIB_LOC = [
    (2017.55, 0), (2018.0, 47_700), (2018.5, 69_933), (2019.0, 115_633),
    (2019.5, 162_913), (2020.0, 213_820), (2020.5, 300_729), (2021.0, 455_154),
    (2021.5, 590_912), (2022.0, 746_008), (2022.5, 911_429), (2023.0, 1_056_518),
    (2023.5, 1_265_702), (2024.0, 1_422_310), (2024.5, 1_577_880),
    (2025.0, 1_678_403), (2025.5, 1_885_341), (2026.0, 2_127_792),
    (2026.5, 2_383_953), (2026.96, 2_551_613),
]

# Linhas da CSLib (contagem no repositório leanprover/cslib em snapshots
# trimestrais, `git archive` + wc -l, em 16/12/2026).
CSLIB_LOC = [
    (2025.45, 0), (2025.5, 2_397), (2025.75, 7_654), (2026.0, 14_342),
    (2026.25, 20_916), (2026.5, 27_299), (2026.75, 44_706), (2026.96, 63_450),
]
CSLIB_ZOOM = 10  # fator de ampliação da curva da CSLib no eixo da Mathlib

# Marcos do slide "O Lean em datas": (ano, título, data, banda, end_x).
# Bandas: A1/A2 acima do eixo, B1–B3 abaixo. end_x ancora o texto à direita
# nesse x (None centra no marco); escolhido para nenhum conector vertical
# cruzar o texto de uma banda mais rasa.
MILESTONES = [
    (2013.55, "Primeiro commit", "Leonardo de Moura, jul 2013", "A1", None),
    (2017.05, "Lean 3", "jan 2017", "A2", None),
    (2017.55, "Nasce a Mathlib", "jul 2017", "B1", None),
    (2021.45, "Liquid Tensor Experiment", "jun 2021", "A1", None),
    (2023.55, "Lean 4; funda-se a Lean FRO", "jul 2023", "B1", None),
    (2024.55, "AlphaProof, prata na IMO", "jul 2024", "A2", None),
    (2025.5, "50+ cursos universitários", "2025", "B2", 938),
    (2026.72, "A história vira livro", "The Proof in the Code, 2026", "B3", 962),
]

TEAL, BLUE, GRAY, TEXT, GRID = "#0891b2", "#0073A3", "#b8c4cc", "#334155", "#e2e8f0"
FONT = "font-family='Helvetica Neue, Helvetica, Arial, sans-serif'"


def fmt(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def svg(w: int, h: int, body: list[str]) -> str:
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' "
            f"width='{w}' height='{h}' {FONT}>\n" + "\n".join(body) + "\n</svg>\n")


def papers() -> str:
    w, h, left, right, top, bottom = 1100, 430, 60, 20, 20, 70
    pw, ph = w - left - right, h - top - bottom
    vmax = 600
    group = pw / 12
    bw = group * 0.36
    y = lambda v: top + ph - v / vmax * ph
    b = []
    for v in range(0, vmax + 1, 100):
        b.append(f"<line x1='{left}' x2='{w-right}' y1='{y(v):.1f}' y2='{y(v):.1f}' stroke='{GRID}'/>")
        b.append(f"<text x='{left-8}' y='{y(v)+5:.1f}' text-anchor='end' font-size='15' fill='{TEXT}'>{v}</text>")
    for i, m in enumerate(MONTHS):
        x0 = left + i * group + group * 0.12
        for j, (vals, color) in enumerate([(PAPERS_2025, GRAY), (PAPERS_2026, TEAL)]):
            v = vals[i]
            x = x0 + j * (bw + 2)
            partial = (j == 1 and i == 11)
            extra = " fill-opacity='0.55'" if partial else ""
            b.append(f"<rect x='{x:.1f}' y='{y(v):.1f}' width='{bw:.1f}' height='{top+ph-y(v):.1f}' fill='{color}'{extra}/>")
            if j == 1:
                label = f"{v}*" if partial else str(v)
                b.append(f"<text x='{x+bw/2:.1f}' y='{y(v)-6:.1f}' text-anchor='middle' font-size='15' "
                         f"font-weight='600' fill='{BLUE}'>{label}</text>")
        b.append(f"<text x='{x0+bw+1:.1f}' y='{top+ph+24}' text-anchor='middle' font-size='16' fill='{TEXT}'>{m}</text>")
    lx = left + 10
    b.append(f"<rect x='{lx}' y='{top+4}' width='16' height='16' fill='{GRAY}'/>")
    b.append(f"<text x='{lx+22}' y='{top+18}' font-size='16' fill='{TEXT}'>2025</text>")
    b.append(f"<rect x='{lx+80}' y='{top+4}' width='16' height='16' fill='{TEAL}'/>")
    b.append(f"<text x='{lx+102}' y='{top+18}' font-size='16' fill='{TEXT}'>2026</text>")
    b.append(f"<text x='{left}' y='{h-12}' font-size='14' fill='#64748b'>* dezembro parcial, até "
             f"{PAPERS_UPDATED}. Fonte: paperswithlean.com/stat (artigos no arXiv com Lean, por mês de submissão).</text>")
    return svg(w, h, b)


def github() -> str:
    w, h, left, right, top, bottom = 1100, 430, 70, 20, 20, 80
    pw, ph = w - left - right, h - top - bottom
    vmax = 7000
    n = len(GITHUB)
    group = pw / n
    bw = group * 0.62
    y = lambda v: top + ph - v / vmax * ph
    b = []
    for v in range(0, vmax + 1, 1000):
        b.append(f"<line x1='{left}' x2='{w-right}' y1='{y(v):.1f}' y2='{y(v):.1f}' stroke='{GRID}'/>")
        b.append(f"<text x='{left-8}' y='{y(v)+5:.1f}' text-anchor='end' font-size='15' fill='{TEXT}'>{fmt(v)}</text>")
    for i, (yr, q, v) in enumerate(GITHUB):
        x = left + i * group + (group - bw) / 2
        color = TEAL if yr == "2026" else (BLUE if yr == "2025" else GRAY)
        b.append(f"<rect x='{x:.1f}' y='{y(v):.1f}' width='{bw:.1f}' height='{top+ph-y(v):.1f}' fill='{color}'/>")
        b.append(f"<text x='{x+bw/2:.1f}' y='{y(v)-6:.1f}' text-anchor='middle' font-size='14' "
                 f"font-weight='600' fill='{TEXT}'>{fmt(v)}</text>")
        b.append(f"<text x='{x+bw/2:.1f}' y='{top+ph+22}' text-anchor='middle' font-size='15' fill='{TEXT}'>{q}</text>")
    for yr in sorted({g[0] for g in GITHUB}):
        idx = [i for i, g in enumerate(GITHUB) if g[0] == yr]
        cx = left + (idx[0] + idx[-1] + 1) / 2 * group
        b.append(f"<text x='{cx:.1f}' y='{top+ph+44}' text-anchor='middle' font-size='16' "
                 f"font-weight='600' fill='{TEXT}'>{yr}</text>")
    b.append(f"<text x='{left}' y='{h-10}' font-size='14' fill='#64748b'>Desenvolvedores que fizeram push "
             f"em repositórios públicos de Lean, por trimestre (sem o agregado da UE). "
             f"Fonte: GitHub Innovation Graph.</text>")
    return svg(w, h, b)


def timeline() -> str:
    """Linha do tempo do Lean com a curva de crescimento da Mathlib
    (estilo do "Lean: The First 10 Years" do deck FLoC 2026 do Leo)."""
    w, h, left, right = 980, 560, 46, 16
    axis_y, caption_y = 348, h - 14
    y0, y1 = 2013, 2027
    px = (w - left - right) / (y1 - y0)
    x = lambda yf: left + (yf - y0) * px
    vmax = 2_600_000
    y = lambda v: axis_y - v / vmax * 232
    bands = {"A1": 76, "A2": 156, "B1": 404, "B2": 462, "B3": 520}
    b = []
    # conectores (antes da curva, para ficarem por baixo)
    for yf, _t, _d, band, _e in MILESTONES:
        ty = bands[band]
        if band.startswith("A"):
            b.append(f"<line x1='{x(yf):.1f}' x2='{x(yf):.1f}' y1='{axis_y-5}' y2='{ty+28}' stroke='#cbd5e1' stroke-width='1.5'/>")
        else:
            b.append(f"<line x1='{x(yf):.1f}' x2='{x(yf):.1f}' y1='{axis_y+5}' y2='{ty-14}' stroke='#cbd5e1' stroke-width='1.5'/>")
    # área + curva da Mathlib
    pts = " ".join(f"{x(yf):.1f},{y(v):.1f}" for yf, v in MATHLIB_LOC)
    first_x, last_x = x(MATHLIB_LOC[0][0]), x(MATHLIB_LOC[-1][0])
    b.append(f"<polygon points='{first_x:.1f},{axis_y} {pts} {last_x:.1f},{axis_y}' fill='{TEAL}' fill-opacity='0.13'/>")
    b.append(f"<polyline points='{pts}' fill='none' stroke='{BLUE}' stroke-width='2.5'/>")
    vlast = MATHLIB_LOC[-1][1]
    b.append(f"<circle cx='{last_x:.1f}' cy='{y(vlast):.1f}' r='5' fill='{BLUE}'/>")
    b.append(f"<text x='{last_x-14:.1f}' y='{y(vlast)-10:.1f}' text-anchor='end' font-size='17' "
             f"font-weight='600' fill='{BLUE}'>2,55 milhões de linhas</text>")
    b.append(f"<text x='585' y='250' text-anchor='end' font-size='16' font-style='italic' "
             f"fill='{BLUE}'>Mathlib (linhas de código)</text>")
    # curva da CSLib, em escala ampliada
    AMBER = "#b45309"
    cpts = " ".join(f"{x(yf):.1f},{y(v*CSLIB_ZOOM):.1f}" for yf, v in CSLIB_LOC)
    b.append(f"<polyline points='{cpts}' fill='none' stroke='{AMBER}' stroke-width='2'/>")
    cx_last, cv_last = x(CSLIB_LOC[-1][0]), CSLIB_LOC[-1][1]
    b.append(f"<circle cx='{cx_last:.1f}' cy='{y(cv_last*CSLIB_ZOOM):.1f}' r='4' fill='{AMBER}'/>")
    b.append(f"<text x='795' y='272' text-anchor='end' font-size='16' font-weight='600' "
             f"fill='{AMBER}'>CSLib: 63 mil linhas</text>")
    b.append(f"<text x='795' y='290' text-anchor='end' font-size='12' "
             f"fill='{AMBER}'>(escala ampliada 10×)</text>")
    # eixo e anos
    b.append(f"<line x1='{left}' x2='{w-right}' y1='{axis_y}' y2='{axis_y}' stroke='{TEXT}' stroke-width='1.5'/>")
    for yr in range(y0, y1 + 1):
        b.append(f"<line x1='{x(yr):.1f}' x2='{x(yr):.1f}' y1='{axis_y}' y2='{axis_y+5}' stroke='{TEXT}'/>")
        if yr < y1:
            b.append(f"<text x='{x(yr+0.5):.1f}' y='{axis_y+26}' text-anchor='middle' font-size='14' "
                     f"fill='{TEXT}'>{yr}</text>")
    # marcos
    for yf, title, date, band, endx in MILESTONES:
        ty = bands[band]
        anchor, tx = "middle", x(yf)
        if endx is not None:
            anchor, tx = "end", endx
        elif tx < 130:
            anchor, tx = "start", max(tx - 70, 6)
        b.append(f"<circle cx='{x(yf):.1f}' cy='{axis_y}' r='4.5' fill='{BLUE}'/>")
        b.append(f"<text x='{tx:.1f}' y='{ty}' text-anchor='{anchor}' font-size='17' font-weight='600' "
                 f"fill='{TEXT}'>{title}</text>")
        b.append(f"<text x='{tx:.1f}' y='{ty+20}' text-anchor='{anchor}' font-size='13' fill='#64748b'>{date}</text>")
    b.append(f"<text x='{left}' y='26' font-size='13' fill='#64748b'>Linhas de código: Mathlib em azul "
             f"(Mathlib 3 até 2023, Mathlib 4 depois; mathlib.org/mathlib_stats) e CSLib em âmbar, ampliada 10× "
             f"(repositório leanprover/cslib). Em 16/12/2026.</text>")
    return svg(w, h, b)


if __name__ == "__main__":
    (OUT / "chart-papers-with-lean.svg").write_text(papers(), encoding="utf-8")
    (OUT / "chart-github-lean.svg").write_text(github(), encoding="utf-8")
    (OUT / "chart-lean-timeline.svg").write_text(timeline(), encoding="utf-8")
    print("ok:", OUT / "chart-papers-with-lean.svg", OUT / "chart-github-lean.svg",
          OUT / "chart-lean-timeline.svg")
