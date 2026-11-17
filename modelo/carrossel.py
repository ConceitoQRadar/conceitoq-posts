"""Gera carrosséis 1080x1350 no padrão visual da ConceitoQ.

Uso: python3 modelo/carrossel.py [C1 C2 ...]
Saída: carrosseis/<id>/<id>_01.png ...
"""
import base64, sys, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
ROOT = D.parent
LOGO = "data:image/png;base64," + base64.b64encode((D / "assets" / "logo-conceitoq.png").read_bytes()).decode()
A = "#2EC4C9"   # verde-água da marca
MUTED = "#81868D"

CARROSSEIS = [
 dict(id="C1", pasta="2026-11-23_C1_documentos-inspecao", tag="Inspeção sanitária",
  capa="7 documentos que costumam ser pedidos <em>logo no início da inspeção</em>",
  capa_sub="Confira se estão em dia antes da visita.",
  itens=[
   ("Organograma e responsabilidades", "Quem responde por quê, com descrições de cargo atualizadas e assinadas."),
   ("Lista mestra de documentos", "Todos os POPs vigentes, com versão e data. Documento obsoleto fora de circulação."),
   ("Registros de treinamento", "Quem foi treinado em quê, quando, e a evidência de que o treinamento funcionou."),
   ("Desvios e CAPA", "Investigação com causa raiz, ação definida, prazo e verificação de eficácia."),
   ("Controle de mudanças", "Cada mudança avaliada quanto ao impacto antes de ser implementada."),
   ("Reclamações", "Registro, investigação e resposta, com análise de tendência."),
   ("Autoinspeções", "Programa, relatórios e o que foi feito com cada achado."),
  ],
  fim="Salva e confere <em>antes da próxima visita.</em>",
  fim_sub="Manda para quem vai receber o inspetor aí.",
  caption="""7 documentos que costumam ser pedidos logo no início de uma inspeção — e que contam a história da sua empresa antes de qualquer pergunta:

1. Organograma e responsabilidades
2. Lista mestra de documentos
3. Registros de treinamento
4. Desvios e CAPA
5. Controle de mudanças
6. Reclamações
7. Autoinspeções

Se algum deles está desatualizado, é por ele que vale começar.

💾 Salva para conferir antes da próxima visita.
📩 Manda para quem vai receber o inspetor aí.

#InspeçãoSanitária #BoasPráticas #BPF #GarantiaDaQualidade #AuditoriaInterna"""),

 dict(id="C2", pasta="2026-11-25_C2_auditoria-interna", tag="Auditoria interna",
  capa="Auditoria interna <em>em 6 passos</em>",
  capa_sub="Do escopo ao relatório que gera ação.",
  itens=[
   ("Defina o escopo", "Qual processo, área e período. Escopo amplo demais vira auditoria rasa."),
   ("Escolha os critérios", "A norma, o requisito legal e o POP interno contra os quais você vai comparar."),
   ("Monte o checklist", "Perguntas abertas, ligadas aos critérios. Checklist é roteiro, não questionário de sim ou não."),
   ("Peça para mostrar", "\"Me mostra o último registro\" vale mais que \"como funciona?\". Entreviste quem executa."),
   ("Registre a evidência", "Cada constatação com o documento, o registro ou a observação que a sustenta."),
   ("Feche com prazo", "Não conformidades com responsável e data. Sem prazo, o achado volta na próxima auditoria."),
  ],
  fim="Manda para <em>quem audita aí.</em>",
  fim_sub="E salva para montar o próximo programa de auditorias.",
  caption="""Auditoria interna que só confirma que está tudo bem não está auditando.

Os 6 passos que fazem a diferença:
1. Defina o escopo
2. Escolha os critérios
3. Monte o checklist
4. Peça para mostrar, não para contar
5. Registre a evidência
6. Feche com prazo e responsável

📩 Manda para quem audita aí na sua empresa.
💾 Salva para o próximo programa de auditorias.

#AuditoriaInterna #GestãoDaQualidade #ISO9001 #BoasPráticas #GarantiaDaQualidade"""),

 dict(id="C3", pasta="2026-11-27_C3_frases-auditor", tag="Auditoria e inspeção", modo="troca",
  capa="5 frases para <em>não dizer ao auditor</em>",
  capa_sub="E o que dizer no lugar.",
  itens=[
   ("\"Sempre foi assim.\"", "\"Esse é o procedimento vigente. Posso mostrar a última revisão.\""),
   ("\"O responsável não está.\"", "\"Na ausência dele, quem responde é o substituto designado. Vou chamar.\""),
   ("\"Depois eu te mando.\"", "\"Vou buscar agora.\" Se não der, registre o pedido e o prazo combinado."),
   ("\"Isso não é comigo.\"", "\"Quem responde por isso é a área responsável. Vou acompanhar você até lá.\""),
   ("\"Nunca deu problema.\"", "\"Monitoramos assim, e este é o último resultado.\""),
  ],
  fim="Manda para a equipe <em>antes da auditoria.</em>",
  fim_sub="Postura conta tanto quanto documento.",
  caption="""Na auditoria, a resposta conta tanto quanto o documento.

5 frases que acendem o alerta do auditor — e o que dizer no lugar:

❌ "Sempre foi assim." → ✅ "Esse é o procedimento vigente."
❌ "O responsável não está." → ✅ "Quem responde é o substituto designado."
❌ "Depois eu te mando." → ✅ "Vou buscar agora."
❌ "Isso não é comigo." → ✅ "Vou chamar a área responsável."
❌ "Nunca deu problema." → ✅ "Este é o último resultado do monitoramento."

📩 Manda para a equipe antes da próxima auditoria.

#Auditoria #InspeçãoSanitária #GarantiaDaQualidade #BoasPráticas #CulturaDaQualidade"""),
]

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#19232D;font-family:'Inter',sans-serif;color:#fff;position:relative;overflow:hidden}}
.rings{{position:absolute;left:430px;top:-130px;width:820px;height:820px}}
.wrap{{position:absolute;inset:0;padding:96px 88px 72px;display:flex;flex-direction:column}}
.tag{{display:flex;align-items:center;gap:16px;font-weight:600;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:{A}}}
.tag i{{width:16px;height:16px;border-radius:50%;background:{A};display:block}}
.tag .n{{margin-left:auto;color:{MUTED};letter-spacing:.08em}}
h1{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:92px;line-height:1.05;letter-spacing:-.02em;margin-top:auto;max-width:900px}}
h1 em, h2 em{{font-style:normal;color:{A}}}
.bar{{width:120px;height:8px;background:{A};border-radius:4px;margin:52px 0 36px}}
p.sub{{font-size:38px;line-height:1.4;color:#C8CBD3;max-width:860px}}
.num{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:200px;line-height:1;color:{A};margin-top:auto;letter-spacing:-.04em}}
h2{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:72px;line-height:1.1;letter-spacing:-.015em;margin-top:28px;max-width:900px}}
p.body{{font-size:42px;line-height:1.42;color:#C8CBD3;max-width:880px;margin-top:40px}}
.lbl{{font-size:26px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-bottom:18px}}
.no{{margin-top:auto;padding:40px 44px;border-radius:24px;background:rgba(255,255,255,.04);border:2px solid rgba(255,255,255,.10)}}
.no .lbl{{color:{MUTED}}}
.no p{{font-size:54px;line-height:1.2;font-weight:600;color:#9AA0A8;text-decoration:line-through;text-decoration-color:rgba(232,161,60,.8);text-decoration-thickness:4px}}
.yes{{margin-top:36px;padding:40px 44px;border-radius:24px;background:rgba(46,196,201,.10);border:2px solid {A}}}
.yes .lbl{{color:{A}}}
.yes p{{font-size:48px;line-height:1.3;font-weight:600;color:#fff}}
.swipe{{font-size:30px;font-weight:600;color:{A};margin-top:44px}}
.foot{{margin-top:auto;padding-top:40px;border-top:2px solid rgba(255,255,255,.12);display:flex;align-items:center;justify-content:space-between}}
.foot img{{height:84px}}
.dots{{display:flex;gap:12px}}
.dots b{{width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.18);display:block}}
.dots b.on{{background:{A}}}
.handle{{font-size:26px;font-weight:600;color:{MUTED}}}
"""

RINGS = f"""<svg class="rings" viewBox="0 0 820 820">
 <g fill="none" stroke="#fff" stroke-opacity=".06" stroke-width="3">
  <circle cx="410" cy="410" r="400"/><circle cx="410" cy="410" r="300"/><circle cx="410" cy="410" r="200"/><circle cx="410" cy="410" r="100"/></g>
 <path d="M410 410 L410 190 A220 220 0 0 1 630 410 Z" fill="{A}" fill-opacity=".10"/>
 <circle cx="525" cy="300" r="20" fill="{A}" fill-opacity=".55"/></svg>"""


def page(inner, i, total):
    dots = "".join(f'<b class="{"on" if k == i else ""}"></b>' for k in range(total))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{RINGS}
<div class="wrap">{inner}
<div class="foot"><img src="{LOGO}"><div class="dots">{dots}</div><div class="handle">@conceitoqconsultoria</div></div>
</div></body></html>"""


def slides(c):
    total = len(c["itens"]) + 2
    out = [page(f"""<div class="tag"><i></i>{c['tag']}</div>
<h1>{c['capa']}</h1><div class="bar"></div><p class="sub">{c['capa_sub']}</p>
<div class="swipe">Arraste para o lado →</div>""", 0, total)]
    for k, (t, b) in enumerate(c["itens"], 1):
        head = f"""<div class="tag"><i></i>{c['tag']}<span class="n">{k}/{len(c['itens'])}</span></div>"""
        if c.get("modo") == "troca":
            inner = head + f"""<div class="no"><div class="lbl">Em vez de</div><p>{t}</p></div>
<div class="yes"><div class="lbl">Diga</div><p>{b}</p></div>"""
        else:
            inner = head + f"""<div class="num">{k:02d}</div><h2>{t}</h2><p class="body">{b}</p>"""
        out.append(page(inner, k, total))
    out.append(page(f"""<div class="tag"><i></i>{c['tag']}</div>
<h1>{c['fim']}</h1><div class="bar"></div><p class="sub">{c['fim_sub']}</p>""", total - 1, total))
    return out


if __name__ == "__main__":
    only = sys.argv[1:]
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for c in CARROSSEIS:
            if only and c["id"] not in only:
                continue
            d = ROOT / "carrosseis" / c["pasta"]
            d.mkdir(parents=True, exist_ok=True)
            for n, h in enumerate(slides(c), 1):
                pg.set_content(h)
                pg.wait_for_timeout(150)
                pg.screenshot(path=str(d / f"{c['id']}_{n:02d}.png"))
            (d / "legenda.txt").write_text(c["caption"], encoding="utf-8")
            print("ok", c["id"], n, "lâminas")
        br.close()
