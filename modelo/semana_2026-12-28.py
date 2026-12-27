"""Semana 28 a 30/12/2026: reflexões sobre Boas Práticas, segurança do paciente e os cuidados da ConceitoQ com cada contrato.

Gera cards (1080x1350), carrosséis (1080x1350) e Shorts/Reels (1080x1920) no padrão ConceitoQ.
Uso: python3 modelo/semana_2026-12-28.py
Saída: semana_2026-12-28/
"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
sys.path.insert(0, str(D))
import carrossel as CR  # reaproveita CSS, anéis e rodapé dos carrosséis

OUT = D.parent / "semana_2026-12-28"
OUT.mkdir(exist_ok=True)


def b64(p):
    return "data:image/png;base64," + base64.b64encode((D / "assets" / p).read_bytes()).decode()


LOGO = {"cq": b64("logo-conceitoq.png"), "radar": b64("logo-radar.png")}
ACC = {"cq": "#2EC4C9", "radar": "#E8A13C"}

TAGS_CQ = "#ConceitoQ #AssuntosRegulatórios #GarantiaDaQualidade #Anvisa"

# ------------------------------------------------------------------ cards do Instagram
TAGS_FIM = "#ConceitoQ #BoasPráticas #SegurançaDoPaciente #GestãoDaQualidade #AssuntosRegulatórios"

CARDS = [
 dict(id="IG01_2026-12-28_11h30", brand="cq", tag="Reflexão de fim de ano", fs=86,
  title="Por trás de cada procedimento, <em>existe um paciente.</em>",
  sub="Boas Práticas não são papel. São a garantia de que o medicamento, o exame ou o produto chega certo a quem precisa.",
  cta="Boas Práticas com propósito",
  caption=f"""Fim de ano é tempo de olhar para trás e lembrar por que fazemos o que fazemos.

Um POP revisado, uma área qualificada, um lote liberado, um exame laudado. Na rotina, parecem tarefas. Na ponta, são pessoas:

→ o paciente que recebe o medicamento certo, na dose certa;
→ a família que confia no resultado do exame;
→ o profissional de saúde que usa um produto seguro.

Boas Práticas Regulatórias existem por causa deles. A norma diz o mínimo. O cuidado com quem está na ponta é o que dá sentido a cada registro.

Que 2027 nos encontre lembrando disso todos os dias.

{TAGS_FIM}"""),

 dict(id="IG02_2026-12-28_18h", brand="cq", tag="Boas Práticas Regulatórias", fs=88,
  title="Conformidade não é o destino. <em>É o caminho.</em>",
  sub="O destino é o paciente seguro e o cliente satisfeito. A norma mostra o mínimo; a cultura da qualidade vai além dele.",
  cta="Comente: o que é qualidade para você?",
  caption=f"""Muita empresa trata a conformidade como linha de chegada: passou na inspeção, missão cumprida.

Mas a inspeção é só uma fotografia. O que protege o paciente é o filme inteiro, todos os dias:
→ o desvio investigado até a causa, e não só registrado;
→ o treinamento que muda o jeito de fazer, e não só a lista de presença;
→ a mudança avaliada antes de ser feita, e não depois do problema.

Quando a conformidade vira cultura, a inspeção deixa de ser susto e vira consequência.

💬 Para você, o que é qualidade além da norma? Conte nos comentários.

{TAGS_FIM}"""),

 dict(id="IG04_2026-12-29_18h", brand="cq", tag="Segurança do paciente", fs=82,
  title="Um desvio no papel pode ser <em>um risco na vida de alguém.</em>",
  sub="Por isso tratamos cada CAPA, cada validação e cada treinamento como cuidado com o paciente final.",
  cta="Fale com a ConceitoQ · link na bio",
  caption=f"""Na planilha, é só uma linha: “desvio nº 47, aberto”.

Na vida real, pode ser um resultado de exame errado, um lote fora de especificação, um equipamento que não foi qualificado como deveria.

É por isso que, na ConceitoQ, nenhum desvio é “só papelada”:
✔ investigamos a causa, não apenas o sintoma;
✔ definimos ações proporcionais ao risco para o paciente;
✔ verificamos a eficácia, para o problema não voltar;
✔ registramos tudo com rastreabilidade, para a sua empresa provar o cuidado que teve.

Qualidade bem feita é invisível para o paciente. E é exatamente assim que deve ser.

📲 Quer revisar a sua gestão de desvios e CAPA em 2027? Chame no WhatsApp pelo link da bio.

{TAGS_FIM} #CAPA #GestãoDeDesvios"""),

 dict(id="IG05_2026-12-30_11h30", brand="cq", tag="Satisfação do cliente", fs=88,
  title="Não entregamos relatórios. <em>Entregamos soluções.</em>",
  sub="Um bom diagnóstico aponta o problema. Uma boa consultoria fica ao lado do cliente até ele estar resolvido.",
  cta="Diagnóstico gratuito · WhatsApp na bio",
  caption=f"""Relatório bonito na gaveta não protege paciente nenhum.

O trabalho da ConceitoQ começa no diagnóstico, mas não termina nele:
→ transformamos achados em um plano possível para a sua realidade;
→ treinamos a sua equipe para que ela seja dona do processo;
→ acompanhamos a implantação e conferimos se funcionou;
→ ajustamos o que for preciso até o resultado aparecer.

A satisfação do cliente, para nós, não é uma nota no fim do projeto. É ver a sua equipe segura na próxima auditoria, na próxima inspeção e no próximo desafio.

📲 Comece 2027 com um diagnóstico gratuito de 30 minutos. Chame no WhatsApp pelo link da bio.

{TAGS_FIM} #Consultoria #SatisfaçãoDoCliente"""),

 dict(id="IG06_2026-12-30_18h", brand="cq", tag="Rumo a 2027", fs=80,
  title="Que 2027 seja o ano em que a qualidade <em>deixa de ser obrigação e vira valor.</em>",
  sub="Obrigado por confiar à ConceitoQ o cuidado com os seus processos, os seus clientes e os seus pacientes. Boas festas!",
  cta="Conte com a gente em 2027",
  caption=f"""Último post de 2026. 🎆

Obrigado a cada empresa, laboratório, serviço de saúde e profissional que confiou à ConceitoQ uma parte tão importante do seu trabalho: o cuidado com quem está na ponta.

Para 2027, o nosso compromisso continua o mesmo:
✔ ouvir antes de propor;
✔ levar soluções que funcionam na sua realidade;
✔ proteger os seus dados e a sua confiança;
✔ colocar a segurança do paciente e a satisfação do cliente no centro de cada decisão.

Que a qualidade seja, no próximo ano, menos obrigação e mais valor para a sua empresa.

Feliz Ano Novo!
Equipe ConceitoQ Consultoria

{TAGS_FIM} #FelizAnoNovo #2027"""),
]

# ------------------------------------------------------------------ carrossel
CARROSSEIS = [
 dict(id="C8", pasta="C8_como-cuidamos-do-seu-contrato", tag="Nosso compromisso",
  capa="Como cuidamos de você <em>quando fechamos um contrato</em>",
  capa_sub="Seis cuidados que a ConceitoQ assume com cada cliente, pensando em quem está na ponta: o paciente.",
  itens=[
   ("Ouvimos antes de propor", "Entendemos a sua operação, o seu porte e as suas dores antes de escrever qualquer proposta."),
   ("Análise crítica do contrato", "Escopo, prazos, normas aplicáveis e responsabilidades claros antes de começar, sem surpresas no caminho."),
   ("Confidencialidade e independência", "Termo de confidencialidade e avaliação de conflito de interesses em todo projeto."),
   ("Seus dados protegidos", "Informações da empresa e dos pacientes tratadas conforme a LGPD, só para a finalidade do contrato."),
   ("Solução sob medida", "Um plano possível para a sua realidade, e não um modelo pronto de outra empresa."),
   ("Acompanhamento até o resultado", "Treinamento, implantação e verificação de eficácia: ficamos até funcionar."),
  ],
  fim="A sua satisfação é <em>o nosso indicador.</em>",
  fim_sub="E a segurança do paciente é a razão de tudo.",
  caption=f"""Como a ConceitoQ cuida de você quando fecha um contrato:

1. Ouvimos antes de propor: entendemos a sua operação e as suas dores primeiro.
2. Análise crítica do contrato: escopo, prazos, normas e responsabilidades claros desde o início.
3. Confidencialidade e independência: termo de confidencialidade e avaliação de conflito de interesses em todo projeto.
4. Seus dados protegidos: informações da empresa e dos pacientes tratadas conforme a LGPD.
5. Solução sob medida: um plano possível para a sua realidade.
6. Acompanhamento até o resultado: ficamos até funcionar.

A sua satisfação é o nosso indicador. A segurança do paciente é a razão de tudo.

📲 Quer conversar sobre um projeto para 2027? Chame no WhatsApp pelo link da bio.

{TAGS_FIM} #Consultoria #LGPD"""),
]

VIDEOS = []

LINKEDIN = {
 "LI_2026-12-29_08h30_como-cuidamos-do-seu-contrato.txt": """Fechar um contrato de consultoria em Boas Práticas é assumir uma responsabilidade que vai além do cliente: ela chega até o paciente.

Por isso, na ConceitoQ, cada contrato começa com seis cuidados:

1. Ouvir antes de propor: entender a operação, o porte e as dores reais da empresa.
2. Análise crítica do contrato: escopo, prazos, normas aplicáveis e responsabilidades claros antes de começar.
3. Confidencialidade e independência: termo de confidencialidade e avaliação de conflito de interesses em todo projeto.
4. Dados protegidos: informações da empresa e dos pacientes tratadas conforme a LGPD, só para a finalidade do contrato.
5. Solução sob medida: um plano possível para aquela realidade, e não um modelo pronto.
6. Acompanhamento até o resultado: treinamento, implantação e verificação de eficácia.

Relatório na gaveta não protege paciente nenhum. O que protege é a solução implantada, a equipe preparada e a evidência organizada.

Obrigado a todos que confiaram na ConceitoQ em 2026. Que 2027 seja o ano em que a qualidade deixa de ser obrigação e vira valor.

#BoasPráticas #SegurançaDoPaciente #GestãoDaQualidade #AssuntosRegulatórios #ConceitoQ""",
}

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
 <div class="tag"><i></i>{p['tag']}{'<span class="badge">Março/2027</span>' if radar else ''}</div>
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
        for nome, txt in LINKEDIN.items():
            (OUT / nome).write_text(txt, encoding="utf-8")
        br.close()
    print("ok")


if __name__ == "__main__":
    main()
