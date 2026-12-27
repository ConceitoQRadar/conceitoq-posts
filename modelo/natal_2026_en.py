"""Card de Natal 2026 da ConceitoQ: feed (1080x1350) e stories/status (1080x1920), no padrão das publicações.
Uso: python3 modelo/natal_2026.py   Saída: natal_2026/
"""
import base64, pathlib, random
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
OUT = D.parent / "natal_2026_en"
OUT.mkdir(exist_ok=True)
LOGO = "data:image/png;base64," + base64.b64encode((D / "assets" / "logo-conceitoq.png").read_bytes()).decode()
A = "#2EC4C9"


def arvore(w):
    """Árvore feita de pontos, como os pontos do radar da marca, com a estrela no topo."""
    rnd = random.Random(2026)
    h = w * 1.18
    pts = []
    linhas = 13
    for i in range(linhas):
        y = 120 + i * (h - 200) / (linhas - 1)
        meia = (i + 1) / linhas * w * 0.44
        n = 2 + i * 2
        for j in range(n):
            x = w / 2 - meia + (2 * meia) * j / (n - 1) if n > 1 else w / 2
            r = rnd.choice([5, 6, 7, 8])
            op = rnd.choice([.35, .5, .7, 1])
            cor = A if rnd.random() > .18 else "#FFFFFF"
            pts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{cor}" fill-opacity="{op}"/>')
    tronco = f'<rect x="{w/2-14}" y="{h-62}" width="28" height="44" rx="6" fill="#81868D" fill-opacity=".6"/>'
    cx, cy, R, r = w / 2, 62, 46, 19
    import math
    est = " ".join(f"{cx + (R if k % 2 == 0 else r) * math.sin(k * math.pi / 5):.1f},"
                   f"{cy - (R if k % 2 == 0 else r) * math.cos(k * math.pi / 5):.1f}" for k in range(10))
    aneis = "".join(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{A}" stroke-opacity="{o}" stroke-width="2"/>'
                    for rr, o in [(70, .35), (100, .18), (132, .08)])
    return (f'<svg class="arv" viewBox="0 0 {w} {h:.0f}" width="{w}" height="{h:.0f}">{aneis}'
            f'<polygon points="{est}" fill="{A}"/>{"".join(pts)}{tronco}</svg>')


def html(alto):
    story = alto == 1920
    w_arv = 540 if story else 330
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{alto}px;background:#19232D;font-family:'Inter',sans-serif;color:#fff;position:relative;overflow:hidden}}
.rings{{position:absolute;left:{560 if story else 520}px;top:{-120 if story else -160}px;width:820px;height:820px}}
.wrap{{position:absolute;inset:0;padding:{140 if story else 96}px 88px {120 if story else 80}px;display:flex;flex-direction:column}}
.tag{{display:inline-flex;align-items:center;gap:16px;font-weight:600;font-size:{30 if story else 26}px;letter-spacing:.18em;text-transform:uppercase;color:{A}}}
.tag i{{width:16px;height:16px;border-radius:50%;background:{A};display:block}}
.arv{{display:block;margin:{70 if story else 36}px auto 0}}
h1{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:{96 if story else 82}px;line-height:1.04;letter-spacing:-.02em;margin-top:auto}}
h1 em{{font-style:normal;color:{A}}}
.bar{{width:120px;height:8px;background:{A};border-radius:4px;margin:{52 if story else 40}px 0 {40 if story else 32}px}}
p.sub{{font-size:{40 if story else 32}px;line-height:1.4;color:#C8CBD3;max-width:900px}}
.foot{{margin-top:auto;padding-top:44px;border-top:2px solid rgba(255,255,255,.12);display:flex;align-items:center;justify-content:space-between}}
.foot img{{height:{104 if story else 92}px}}
.cta{{font-size:{28 if story else 24}px;font-weight:600;color:{A};text-align:right;line-height:1.3}}
.handle{{display:block;color:#81868D;font-weight:500;margin-top:6px}}
</style></head><body>
<svg class="rings" viewBox="0 0 820 820"><g fill="none" stroke="#fff" stroke-opacity=".06" stroke-width="3">
<circle cx="410" cy="410" r="400"/><circle cx="410" cy="410" r="300"/><circle cx="410" cy="410" r="200"/><circle cx="410" cy="410" r="100"/></g></svg>
<div class="wrap">
 <div class="tag"><i></i>Season’s greetings · Christmas 2026</div>
 {arvore(w_arv)}
 <h1>Merry Christmas and a <em>2027</em> of quality in every detail.</h1>
 <div class="bar"></div>
 <p class="sub">Thank you to our clients, partners and friends for your trust throughout 2026. May the new year bring health, achievements and good practices in everything we do together.</p>
 <div class="foot"><img src="{LOGO}"><div class="cta">conceitoq.com<span class="handle">@conceitoqconsultoria</span></div></div>
</div></body></html>"""


LEGENDA = """Merry Christmas! 🎄

Thank you to every client, partner and friend who walked alongside ConceitoQ in 2026. Every audit, every validation, every revised procedure and every conversation about good practices was built together with you.

May 2027 arrive with health, achievements and quality in every detail.

Season's greetings!
The ConceitoQ Consultoria team

#ConceitoQ #MerryChristmas #SeasonsGreetings #QualityManagement #GoodPractices"""

WHATSAPP = """Hello! 🎄

As the year comes to a close, ConceitoQ Consultoria would like to thank you for your trust and partnership in 2026.

We wish you and your team a Merry Christmas and a 2027 full of health, achievements and quality in every detail.

Season's greetings!
André Lopes
ConceitoQ Consultoria · conceitoq.com"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for alto, nome in [(1350, "Christmas2026_feed_1080x1350.png"), (1920, "Christmas2026_stories_status_1080x1920.png")]:
            pg = br.new_page(viewport={"width": 1080, "height": alto})
            pg.set_content(html(alto)); pg.wait_for_timeout(200)
            pg.screenshot(path=str(OUT / nome))
        br.close()
    (OUT / "Instagram_caption_EN.txt").write_text(LEGENDA, encoding="utf-8")
    (OUT / "WhatsApp_message_EN.txt").write_text(WHATSAPP, encoding="utf-8")


if __name__ == "__main__":
    main()
