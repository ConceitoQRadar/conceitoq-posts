"""Semana 30/11 a 04/12/2026: 2026 em revista e o que fazer em 2027.

Gera cards (1080x1350), carrosséis (1080x1350) e Shorts/Reels (1080x1920) no padrão ConceitoQ.
Uso: python3 modelo/semana_2026-11-30.py
Saída: semana_2026-11-30/
"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
sys.path.insert(0, str(D))
import carrossel as CR  # reaproveita CSS, anéis e rodapé dos carrosséis

OUT = D.parent / "semana_2026-11-30"
OUT.mkdir(exist_ok=True)


def b64(p):
    return "data:image/png;base64," + base64.b64encode((D / "assets" / p).read_bytes()).decode()


LOGO = {"cq": b64("logo-conceitoq.png"), "radar": b64("logo-radar.png")}
ACC = {"cq": "#2EC4C9", "radar": "#E8A13C"}

TAGS_CQ = "#ConceitoQ #AssuntosRegulatórios #GarantiaDaQualidade #Anvisa"

# ------------------------------------------------------------------ cards do Instagram
CARDS = [
 dict(id="IG01_2026-11-30_11h", brand="cq", tag="2026 em revista",
  title="A Anvisa abriu 2026 com <em>161 temas</em> na agenda.",
  sub="Quantos deles mexem com a sua empresa — e quantos você já colocou no plano de 2027?",
  cta="Planejamento regulatório 2027",
  caption=f"""A Agenda Regulatória 2026-2027 da Anvisa trouxe 161 temas prioritários para dois anos.

Nem todo tema vira norma nova. Mas cada um sinaliza onde a regra pode mudar — e quem descobre a mudança só quando ela é publicada começa atrasado.

Uma pergunta para fechar o ano:
👉 Quantos desses temas tocam os seus produtos, processos e fornecedores?
👉 Quantos já estão no seu plano de 2027?

Esta semana vamos revisar o que marcou 2026 na área regulada e o que fazer com isso em 2027.

💾 Salva e acompanha a série.

{TAGS_CQ} #AgendaRegulatória #Planejamento2027"""),

 dict(id="IG03_2026-12-01_11h", brand="cq", tag="Prazo em 2027",
  title="<em>03/03/2027:</em> fim da transição do SNCR.",
  sub="Receitas de controle especial e sujeitas à retenção passam pela numeração nacional. Farmácia, prescritor e plataforma de receita eletrônica precisam estar prontos.",
  cta="RDC 1.000/2025 · prazo prorrogado",
  caption=f"""Anote: 03/03/2027.

É o novo prazo de transição para o Sistema Nacional de Controle de Receituários (SNCR), criado pela RDC 1.000/2025. A Anvisa prorrogou a transição no fim de outubro.

O que muda: a numeração das receitas de controle especial (RCE) e das receitas sujeitas à retenção passa a ser gerida em uma base nacional.

Quem precisa se mexer:
→ farmácias e drogarias que dispensam esses medicamentos;
→ prescritores e estabelecimentos de saúde;
→ empresas que desenvolvem ou operam sistemas de prescrição eletrônica.

Prazo prorrogado não é prazo cumprido. Três meses passam rápido com fim de ano no meio.

📩 Manda para quem cuida disso aí.

{TAGS_CQ} #SNCR #ReceitaEletrônica #ControleEspecial #Farmácia"""),

 dict(id="IG04_2026-12-01_18h", brand="cq", tag="Pergunta de fim de ano",
  title="Sua empresa <em>leu</em> 2026 ou só atravessou o ano?",
  sub="Atravessar é reagir à norma quando ela chega. Ler é saber, antes, o que muda, para quem e até quando.",
  cta="Comente LI ou ATRAVESSEI",
  caption=f"""Pergunta honesta para quem trabalha com Qualidade e Regulatório:

Em 2026, a sua empresa leu as mudanças ou atravessou o ano reagindo a elas?

Atravessar é descobrir a norma na auditoria do cliente, no e-mail da associação ou na inspeção.
Ler é ter, toda semana, a lista do que mudou, para quem e até quando.

A diferença aparece em 2027: quem leu chega com plano. Quem atravessou chega com urgência.

💬 Comente LI ou ATRAVESSEI. Sem julgamento: o primeiro passo é saber onde você está.

{TAGS_CQ} #GestãoDaQualidade #ComplianceRegulatório"""),

 dict(id="IG06_2026-12-02_18h", brand="radar", tag="Radar ConceitoQ",
  title="Num só dia, <em>38 atos</em> tornaram sem efeito autorizações de 6 distribuidoras.",
  sub="Estavam todos no Diário Oficial de 24/11. A pergunta é se algum era seu fornecedor — e quem na sua empresa ficou sabendo.",
  cta="Comente RADAR",
  caption="""Em 24/11/2026, o Diário Oficial da União trouxe 48 atos da Anvisa. 38 deles tornavam sem efeito concessões e alterações de Autorização de Funcionamento (AFE) de seis distribuidoras de medicamentos, produtos para saúde e cosméticos.

Ato de duas linhas, sem manchete. E com impacto direto em qualificação de fornecedores: comprar de quem não tem AFE vigente é risco regulatório para quem compra.

É para isso que estamos construindo o Radar ConceitoQ:
→ o DOU lido todo dia útil, com curadoria de especialista (a IA ajuda a ler, a decisão é humana);
→ alerta do que afeta o seu segmento e os seus fornecedores;
→ link para a publicação oficial e trilha de auditoria.

O Radar está em piloto, com vagas para empresas fundadoras.
💬 Comente RADAR ou chame no direct.

#RadarConceitoQ #QualificaçãoDeFornecedores #AFE #Anvisa #DiárioOficial #ComplianceRegulatório"""),

 dict(id="IG07_2026-12-03_11h", brand="cq", tag="Cosméticos",
  title="24 meses parecem muito. <em>Até virarem 6.</em>",
  sub="A RDC 1.029/2026 atualizou a lista de substâncias proibidas em cosméticos, higiene e perfumes. Produtos já regularizados têm 24 meses para se adequar.",
  cta="Comece pela revisão de fórmulas",
  caption=f"""Em junho de 2026, a RDC 1.029/2026 internalizou a Resolução Mercosul GMC 06/25 e atualizou a lista de substâncias proibidas em cosméticos, produtos de higiene pessoal e perfumes. Junto com ela, a RDC 1.030/2026 atualizou os requisitos das substâncias permitidas.

Para produtos já regularizados que não atendem às novas regras, o prazo de adequação é de 24 meses.

Prazo longo tem uma armadilha: ele parece não ter dono. Quando alguém olha de novo, sobram meses para reformular, testar estabilidade, revisar rotulagem e esgotar estoque.

Em 2027, comece por aqui:
1. Cruzar as fórmulas vigentes com as listas novas.
2. Separar o que precisa reformular do que só precisa revisar rótulo.
3. Colocar cada produto com dono e data no plano de ação.

📩 Manda para o P&D e o Regulatório.

{TAGS_CQ} #Cosméticos #RDC1029 #Mercosul #PeD"""),

 dict(id="IG09_2026-12-04_11h", brand="cq", tag="Laboratórios analíticos",
  title="Reblas em 2027: <em>a ISO/IEC 17025 virou a régua.</em>",
  sub="A RDC 1.039/2026 consolidou as Boas Práticas para laboratórios analíticos e exige SGQ conforme a 17025 para habilitar ou renovar.",
  cta="Diagnóstico do SGQ do laboratório",
  caption=f"""Em agosto de 2026, a RDC 1.039/2026 consolidou as Boas Práticas para Laboratórios Analíticos que fazem ensaios em produtos sob vigilância sanitária, revogando as RDCs 512/2021 e 928/2024.

Pontos que pesam em 2027:
→ Sistema de Gestão da Qualidade conforme a ABNT NBR ISO/IEC 17025 vigente, com justificativa técnica para o que não se aplica;
→ habilitação e renovação na Reblas com comprovação do SGQ implementado;
→ auditorias internas com rastreabilidade até a eficácia das ações, treinamentos documentados e critérios para subcontratação.

Se o seu laboratório vai renovar a habilitação ou buscar a Reblas, 2027 começa agora.

👉 Quer um diagnóstico do SGQ do laboratório contra a 17025? Link na bio.

{TAGS_CQ} #ISO17025 #Reblas #LaboratórioAnalítico #RDC1039"""),

 dict(id="IG10_2026-12-04_18h", brand="cq", tag="Planejamento 2027",
  title="Comece 2027 sabendo <em>onde estão os seus riscos.</em>",
  sub="Em 30 minutos, olhamos o seu cenário regulatório e apontamos as três prioridades do primeiro trimestre.",
  cta="Diagnóstico gratuito · WhatsApp na bio",
  caption=f"""Janeiro chega com orçamento novo, metas novas e a mesma pergunta: por onde começar?

Na área regulada, a resposta costuma estar em três lugares:
→ o que mudou em 2026 e ainda não foi implementado;
→ os prazos que vencem no primeiro semestre;
→ os achados abertos de auditorias e inspeções.

Em uma conversa gratuita de 30 minutos, olhamos o seu cenário e apontamos as três prioridades do primeiro trimestre de 2027. Sem compromisso.

📲 Agende pelo WhatsApp no link da bio.

{TAGS_CQ} #Planejamento2027 #Consultoria #InspeçãoSanitária"""),
]

# ------------------------------------------------------------------ carrosséis
CARROSSEIS = [
 dict(id="C4", pasta="C4_2026-em-7-marcos", tag="2026 em revista",
  capa="2026 na área regulada <em>em 7 marcos</em>",
  capa_sub="O que mudou e o que leva para o plano de 2027.",
  itens=[
   ("Agenda com 161 temas", "A Agenda Regulatória 2026-2027 da Anvisa definiu 161 temas prioritários para dois anos. É o mapa do que pode mudar."),
   ("Novo marco da cannabis", "Cinco RDCs em fevereiro, da 1.011 à 1.015/2026, regulamentaram cultivo, produção e produtos. Vigência desde 04/08/2026."),
   ("Farmacopeia Brasileira, 8ª edição", "Aprovada pela RDC 1.026/2026, com novas edições dos formulários e da Farmacopeia Homeopática."),
   ("Reliance e filas", "A IN 442/2026 ajustou o procedimento otimizado com autoridades estrangeiras equivalentes. Medidas excepcionais miraram as filas de registro."),
   ("Cosméticos: listas novas", "As RDCs 1.029 e 1.030/2026 atualizaram substâncias proibidas e permitidas. Adequação dos já regularizados em 24 meses."),
   ("Laboratórios e a 17025", "A RDC 1.039/2026 consolidou as Boas Práticas para laboratórios analíticos e a habilitação na Reblas."),
   ("Receitas: SNCR", "A numeração nacional de receitas de controle especial (RDC 1.000/2025) teve a transição prorrogada para 03/03/2027."),
  ],
  fim="Qual desses <em>entra no seu plano de 2027?</em>",
  fim_sub="Salva e manda para quem planeja o ano aí.",
  caption=f"""2026 na área regulada em 7 marcos:

1. Agenda Regulatória 2026-2027 com 161 temas
2. Novo marco da cannabis medicinal (RDCs 1.011 a 1.015/2026)
3. Farmacopeia Brasileira, 8ª edição (RDC 1.026/2026)
4. Reliance e medidas para as filas de análise (IN 442/2026)
5. Cosméticos: novas listas de substâncias (RDCs 1.029 e 1.030/2026)
6. Laboratórios analíticos e a ISO/IEC 17025 (RDC 1.039/2026)
7. SNCR: transição prorrogada para 03/03/2027

Nem todo marco afeta todo mundo. Mas todo plano de 2027 deveria começar perguntando: qual destes é meu?

💾 Salva e manda para quem planeja o ano aí.

{TAGS_CQ} #Retrospectiva2026 #Planejamento2027"""),

 dict(id="C5", pasta="C5_plano-2027-em-5-passos", tag="Planejamento 2027",
  capa="Plano regulatório 2027 <em>em 5 passos</em>",
  capa_sub="Do que mudou em 2026 ao que entra na agenda da equipe.",
  itens=[
   ("Liste o que mudou", "Normas, guias e prazos publicados em 2026 que tocam os seus produtos, processos e fornecedores."),
   ("Separe por impacto", "O que exige ação, o que exige só revisão de documento e o que não se aplica, com a justificativa registrada."),
   ("Coloque data e dono", "Cada ação com responsável e prazo. Prazo da norma não é prazo interno: o interno vem antes."),
   ("Defina a evidência", "Para cada ação, o registro que vai provar que foi feita. É o que o inspetor vai pedir."),
   ("Monitore toda semana", "O plano envelhece no dia seguinte. Quem acompanha o DOU com regularidade ajusta antes de virar urgência."),
  ],
  fim="2027 começa <em>no plano, não no prazo.</em>",
  fim_sub="Manda para quem vai montar o plano aí.",
  caption=f"""Plano regulatório para 2027 em 5 passos:

1. Liste o que mudou em 2026 e toca os seus produtos, processos e fornecedores.
2. Separe por impacto: ação, revisão de documento ou não se aplica (com justificativa).
3. Coloque data e dono. O prazo interno vem antes do prazo da norma.
4. Defina a evidência que vai provar cada ação.
5. Monitore toda semana. O plano envelhece no dia seguinte.

2027 começa no plano, não no prazo.

📩 Manda para quem vai montar o plano aí.
💾 Salva para a reunião de planejamento.

{TAGS_CQ} #Planejamento2027 #GestãoDaQualidade #PlanoDeAção"""),
]

# ------------------------------------------------------------------ vídeos (Shorts e Reel)
VIDEOS = [
 dict(id="YT01_2026-12-01_12h", brand="cq", tag="2026 em revista",
  title="161 temas na agenda da Anvisa. <em>Quantos são seus?</em>",
  sub="Planejar 2027 começa por saber o que pode mudar para os seus produtos e processos.",
  yt_title="161 temas na agenda da Anvisa: quantos são seus? #Shorts"),
 dict(id="YT02_2026-12-02_12h", brand="cq", tag="Prazo em 2027",
  title="<em>03/03/2027:</em> fim da transição do SNCR.",
  sub="Farmácias, prescritores e plataformas de receita eletrônica precisam estar prontos para a numeração nacional.",
  yt_title="SNCR: o prazo de 03/03/2027 para receitas de controle especial #Shorts"),
 dict(id="RL08_2026-12-03_18h", brand="cq", tag="Fechamento de 2026",
  title="3 perguntas para <em>fechar 2026</em> sem levar pendência para 2027.",
  sub="1. O que mudou e ainda não foi implementado?  2. Que prazo vence no primeiro semestre?  3. Que achado de auditoria segue aberto?",
  yt_title="3 perguntas para fechar 2026 na área regulada #Shorts"),
 dict(id="YT04_2026-12-04_12h", brand="cq", tag="Planejamento 2027",
  title="2027 começa <em>no plano, não no prazo.</em>",
  sub="Liste o que mudou, separe por impacto, dê data e dono, defina a evidência e monitore toda semana.",
  yt_title="Plano regulatório 2027 em 5 passos #Shorts"),
]


def card_html(p):
    a = ACC[p["brand"]]
    logo_h = 92 if p["brand"] == "cq" else 74
    radar = p["brand"] == "radar"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#19232D;font-family:'Inter',sans-serif;color:#fff;position:relative;overflow:hidden}}
.rings{{position:absolute;left:430px;top:-130px;width:820px;height:820px}}
.wrap{{position:absolute;inset:0;padding:96px 88px 80px;display:flex;flex-direction:column}}
.tag{{display:inline-flex;align-items:center;gap:16px;font-weight:600;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:{a}}}
.tag i{{width:16px;height:16px;border-radius:50%;background:{a};display:block}}
.badge{{margin-left:18px;font-size:20px;letter-spacing:.14em;padding:8px 16px;border:2px solid {a};border-radius:40px}}
h1{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:{p.get('fs',84)}px;line-height:1.06;letter-spacing:-.02em;margin-top:auto;max-width:900px}}
h1 em{{font-style:normal;color:{a}}}
.bar{{width:120px;height:8px;background:{a};border-radius:4px;margin:56px 0 40px}}
p.sub{{font-size:36px;line-height:1.4;color:#C8CBD3;max-width:880px}}
.foot{{margin-top:auto;padding-top:44px;border-top:2px solid rgba(255,255,255,.12);display:flex;align-items:center;justify-content:space-between}}
.foot img{{height:{logo_h}px}}
.cta{{font-size:24px;font-weight:600;color:{a};text-align:right;max-width:420px;line-height:1.3}}
.handle{{display:block;color:#81868D;font-weight:500;margin-top:6px}}
</style></head><body>{CR.RINGS.replace(CR.A, a, 1) if radar else CR.RINGS}
<div class="wrap">
 <div class="tag"><i></i>{p['tag']}{'<span class="badge">Em piloto</span>' if radar else ''}</div>
 <h1>{p['title']}</h1><div class="bar"></div><p class="sub">{p['sub']}</p>
 <div class="foot"><img src="{LOGO[p['brand']]}"><div class="cta">{p['cta']}<span class="handle">@conceitoqconsultoria</span></div></div>
</div></body></html>"""


def video_html(p, stage):
    a = ACC[p["brand"]]
    t = 1 if stage >= 2 else 0
    s = 1 if stage >= 3 else 0
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#19232D;font-family:'Inter',sans-serif;color:#fff;position:relative;overflow:hidden}}
.rings{{position:absolute;left:330px;top:-60px;width:1000px;height:1000px}}
.wrap{{position:absolute;inset:0;padding:200px 88px 300px;display:flex;flex-direction:column}}
.tag{{display:inline-flex;align-items:center;gap:18px;font-weight:600;font-size:30px;letter-spacing:.18em;text-transform:uppercase;color:{a}}}
.tag i{{width:18px;height:18px;border-radius:50%;background:{a};display:block}}
h1{{font-family:'Inter Display','Inter',sans-serif;font-weight:700;font-size:96px;line-height:1.06;letter-spacing:-.02em;margin-top:auto;opacity:{t}}}
h1 em{{font-style:normal;color:{a}}}
.bar{{width:140px;height:10px;background:{a};border-radius:5px;margin:64px 0 48px;opacity:{t}}}
p.sub{{font-size:42px;line-height:1.4;color:#C8CBD3;opacity:{s}}}
.foot{{margin-top:auto;padding-top:52px;border-top:2px solid rgba(255,255,255,.12);display:flex;flex-direction:column;gap:28px}}
.foot img{{height:104px;align-self:flex-start}}
.cta{{font-size:32px;font-weight:600;color:{a}}}
.handle{{color:#81868D;font-weight:500;font-size:28px}}
</style></head><body>{CR.RINGS}
<div class="wrap">
 <div class="tag"><i></i>{p['tag']}</div>
 <h1>{p['title']}</h1><div class="bar"></div><p class="sub">{p['sub']}</p>
 <div class="foot"><img src="{LOGO[p['brand']]}"><div class="cta">conceitoq.com</div><div class="handle">YouTube · Boas Práticas PodCast · @conceitoqconsultoria</div></div>
</div></body></html>"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for p in CARDS:
            pg.set_content(card_html(p)); pg.wait_for_timeout(150)
            pg.screenshot(path=str(OUT / f"{p['id']}.png"))
            (OUT / f"{p['id']}.txt").write_text(p["caption"], encoding="utf-8")
        for c in CARROSSEIS:
            d = OUT / c["pasta"]; d.mkdir(exist_ok=True)
            for n, h in enumerate(CR.slides(c), 1):
                pg.set_content(h); pg.wait_for_timeout(150)
                pg.screenshot(path=str(d / f"{c['id']}_{n:02d}.png"))
            (d / "legenda.txt").write_text(c["caption"], encoding="utf-8")
        pv = br.new_page(viewport={"width": 1080, "height": 1920})
        for v in VIDEOS:
            for s in (1, 2, 3):
                pv.set_content(video_html(v, s)); pv.wait_for_timeout(150)
                pv.screenshot(path=str(OUT / f"_{v['id']}_s{s}.png"))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                "-loop", "1", "-t", "1.8", "-i", str(OUT / f"_{v['id']}_s1.png"),
                "-loop", "1", "-t", "3.3", "-i", str(OUT / f"_{v['id']}_s2.png"),
                "-loop", "1", "-t", "10.5", "-i", str(OUT / f"_{v['id']}_s3.png"),
                "-f", "lavfi", "-t", "14", "-i", "anullsrc=r=44100:cl=stereo",
                "-filter_complex", "[0][1]xfade=transition=fade:duration=0.8:offset=1.0[a];[a][2]xfade=transition=fade:duration=0.8:offset=3.5,format=yuv420p,fps=30[v]",
                "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(OUT / f"{v['id']}.mp4")], check=True)
        br.close()
    print("ok")


if __name__ == "__main__":
    main()
