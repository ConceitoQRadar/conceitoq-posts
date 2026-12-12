"""Semana 14 a 18/12/2026: as perguntas do inspetor, o custo de descobrir tarde e o Radar em março de 2027.

Gera cards (1080x1350), carrosséis (1080x1350) e Shorts/Reels (1080x1920) no padrão ConceitoQ.
Uso: python3 modelo/semana_2026-12-14.py
Saída: semana_2026-12-14/
"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
sys.path.insert(0, str(D))
import carrossel as CR  # reaproveita CSS, anéis e rodapé dos carrosséis

OUT = D.parent / "semana_2026-12-14"
OUT.mkdir(exist_ok=True)


def b64(p):
    return "data:image/png;base64," + base64.b64encode((D / "assets" / p).read_bytes()).decode()


LOGO = {"cq": b64("logo-conceitoq.png"), "radar": b64("logo-radar.png")}
ACC = {"cq": "#2EC4C9", "radar": "#E8A13C"}

TAGS_CQ = "#ConceitoQ #AssuntosRegulatórios #GarantiaDaQualidade #Anvisa"

# ------------------------------------------------------------------ cards do Instagram
TAGS_RADAR = "#RadarConceitoQ #ConceitoQ #AssuntosRegulatórios #DiárioOficial #ComplianceRegulatório"

CARDS = [
 dict(id="IG01_2026-12-14_11h30", brand="cq", tag="A pergunta do inspetor", fs=80,
  title="“Quando a sua empresa soube?” <em>Você responde em 5 minutos?</em>",
  sub="Na inspeção, não basta cumprir a norma nova. É preciso provar quando ela chegou, quem avaliou o impacto e o que foi feito.",
  cta="Comente 5 MINUTOS",
  caption=f"""Toda norma nova traz uma pergunta escondida. Ela não está no texto da RDC. Ela aparece na inspeção:

“Quando a empresa tomou conhecimento desta mudança?”

E logo depois:
→ Quem avaliou o impacto?
→ Onde está o registro dessa avaliação?
→ O que foi feito, e com que prazo?

Se a resposta depende de procurar e-mail antigo, lembrar de uma reunião ou ligar para alguém que saiu da empresa, o problema não é a norma. É o caminho que ela percorre até virar ação.

Esta semana vamos falar das perguntas que mais derrubam equipes de Qualidade e Regulatório na frente do inspetor. E de como chegar a 2027 com as respostas prontas.

💬 Comente 5 MINUTOS se você quer saber como montar essa resposta. A gente chama no direct.

{TAGS_CQ} #InspeçãoSanitária #ControleDeMudanças #BoasPráticas"""),

 dict(id="IG03_2026-12-15_11h30", brand="radar", tag="Radar ConceitoQ", fs=82,
  title="<em>72 atos</em> da Anvisa num único dia. Quem leu os seus?",
  sub="Depois do feriado de 20/11, o Diário Oficial de 23/11 acumulou. Quem lê tudo à mão escolhe o que pular, e nem sempre escolhe certo.",
  cta="Comente RADAR · lista de fundadores",
  caption=f"""23/11/2026. Primeiro dia útil depois do feriado.

O Radar ConceitoQ leu o Diário Oficial e encontrou 72 atos da Anvisa em uma única edição. Recolhimentos, cancelamentos, autorizações, despachos, retificações.

Agora pense na sua equipe nesse dia:
→ alguém leu os 72?
→ alguém sabia quais tocavam o seu segmento, o seu produto, o seu fornecedor?
→ alguém registrou que leu?

É exatamente esse dia que o Radar ConceitoQ foi feito para resolver:
✔ o DOU lido todo dia útil;
✔ curadoria de especialista: a IA ajuda a ler, a decisão é humana;
✔ alerta só do que afeta você, com o link da publicação oficial;
✔ trilha de auditoria de cada decisão, pronta para a inspeção.

🚀 Lançamento em março de 2027. Empresas fundadoras entram antes, com condição especial.

💬 Comente RADAR para entrar na lista de fundadores.

{TAGS_RADAR}"""),

 dict(id="IG04_2026-12-15_18h", brand="cq", tag="Qualificação de fornecedores", fs=80,
  title="Seu fornecedor perdeu a AFE ontem. <em>Quando você vai saber?</em>",
  sub="Na próxima auditoria? Na próxima compra? Ou quando o lote já estiver no seu estoque?",
  cta="Comente FORNECEDOR",
  caption=f"""Cancelamento de AFE, CBPF indeferida, interdição de lote. Tudo isso sai no Diário Oficial, em atos de duas linhas, sem manchete.

A sua empresa continua comprando, recebendo e liberando. Até que alguém percebe.

Três perguntas para fazer ainda esta semana:
1. Quantos fornecedores críticos você tem hoje?
2. Com que frequência a situação regulatória deles é conferida?
3. Se um deles perder a autorização amanhã, quem fica sabendo, e em quanto tempo?

Se alguma resposta for “depende” ou “na próxima requalificação”, existe uma janela de risco aberta na sua cadeia.

Qualificação de fornecedores não é um arquivo que se atualiza uma vez por ano. É um monitoramento.

💬 Comente FORNECEDOR e mandamos um roteiro para revisar a qualificação dos seus críticos.

{TAGS_CQ} #QualificaçãoDeFornecedores #AFE #CadeiaDeSuprimentos"""),

 dict(id="IG06_2026-12-16_18h", brand="cq", tag="Integridade de dados", fs=84,
  title="Seu sistema registra <em>quem apagou o quê?</em>",
  sub="Trilha de auditoria não é opcional em sistema que sustenta decisão de Boas Práticas. Planilha sem controle não tem trilha.",
  cta="Validação de sistemas computadorizados",
  caption=f"""Pergunta direta para quem usa sistemas, planilhas e softwares em processos de Boas Práticas:

Se um resultado for alterado hoje, você consegue mostrar amanhã:
→ quem alterou?
→ quando?
→ o que havia antes e o que ficou depois?
→ por quê?

Na fabricação de medicamentos, a IN 134/2022 da Anvisa trata dos sistemas computadorizados e da trilha de auditoria. Mas a lógica vale para laboratório, distribuição, produtos para saúde e pesquisa clínica: dado que sustenta uma decisão de qualidade precisa ser confiável, rastreável e inalterável sem registro.

A planilha que “sempre funcionou” costuma ser o primeiro achado de integridade de dados.

👉 A ConceitoQ valida sistemas computadorizados e avalia integridade de dados. Chame no WhatsApp pelo link da bio.

{TAGS_CQ} #IntegridadeDeDados #ValidaçãoDeSistemas #IN134 #DataIntegrity"""),

 dict(id="IG07_2026-12-17_11h30", brand="cq", tag="Pergunta de diretoria", fs=82,
  title="Se o inspetor chegasse <em>amanhã às 8h</em>, sua equipe estaria pronta?",
  sub="Prontidão de inspeção não se faz na véspera. Faz-se com rotina, evidência organizada e um ensaio antes do dia real.",
  cta="Inspeção simulada ConceitoQ",
  caption=f"""Imagine a cena: 8h da manhã, recepção, o inspetor apresenta a credencial.

Nos próximos 30 minutos, a sua equipe vai precisar:
→ apresentar quem acompanha a inspeção e quem responde por cada área;
→ achar os registros pedidos sem correr pelos corredores;
→ explicar desvios, CAPAs e mudanças com começo, meio e fim.

A diferença entre uma inspeção tranquila e uma inspeção difícil quase nunca está no dia. Está nos meses anteriores.

Uma inspeção simulada mostra onde a sua equipe trava antes que alguém de fora perceba. É desconfortável. E é muito mais barato do que um relatório com exigências.

📲 Quer uma inspeção simulada no primeiro trimestre de 2027? Chame no WhatsApp pelo link da bio.

{TAGS_CQ} #InspeçãoSanitária #AuditoriaInterna #Prontidão"""),

 dict(id="IG09_2026-12-18_11h30", brand="radar", tag="Radar ConceitoQ", fs=80,
  title="Março de 2027: o Diário Oficial <em>lido por você</em>, todo dia útil.",
  sub="Alerta do que afeta o seu segmento, os seus fornecedores e o seu CNPJ, com curadoria de especialista e link oficial.",
  cta="Lista de fundadores · comente RADAR",
  caption=f"""O Radar ConceitoQ chega ao mercado em março de 2027.

O que ele faz:
✔ lê o Diário Oficial da União todo dia útil;
✔ separa o que é da Anvisa e do seu segmento;
✔ avisa quando o ato cita o seu CNPJ ou o de um fornecedor;
✔ entrega um resumo com ação, responsável e o link oficial;
✔ guarda a trilha de auditoria de cada decisão, para a sua empresa validar e apresentar na inspeção.

O que ele não faz: substituir o seu responsável técnico. Ele dá tempo para que essa pessoa decida antes, e não depois.

Empresas fundadoras entram antes do lançamento, ajudam a moldar o produto e têm condição especial.

💬 Comente RADAR ou chame no direct para entrar na lista.

{TAGS_RADAR} #Lançamento2027"""),

 dict(id="IG10_2026-12-18_18h", brand="cq", tag="Antes do recesso", fs=80,
  title="O que você <em>não quer repetir</em> em 2027?",
  sub="Achado repetido, prazo perdido, fornecedor que surpreendeu, norma descoberta tarde. Conte para nós: a gente responde com um plano.",
  cta="Diagnóstico gratuito · WhatsApp na bio",
  caption=f"""Última sexta-feira antes do recesso de muita gente. Uma pergunta para levar na mala:

O que aconteceu em 2026 na sua área de Qualidade ou Regulatório que você não quer viver de novo em 2027?

→ o mesmo achado de auditoria pela segunda vez?
→ um prazo de adequação que apertou no fim?
→ um fornecedor que mudou de situação sem ninguém perceber?
→ uma norma que chegou pelo cliente, e não pela sua equipe?

Responda nos comentários ou no direct. Para as primeiras empresas que escreverem, fazemos uma conversa gratuita de 30 minutos em janeiro e devolvemos as três prioridades do primeiro trimestre.

📲 WhatsApp no link da bio.

{TAGS_CQ} #Planejamento2027 #Consultoria #GestãoDaQualidade"""),
]

# ------------------------------------------------------------------ carrosséis
CARROSSEIS = [
 dict(id="C6", pasta="C6_7-perguntas-do-inspetor", tag="A pergunta do inspetor",
  capa="7 perguntas que o inspetor <em>pode fazer em 2027</em>",
  capa_sub="Quantas a sua equipe responde hoje, com evidência na mão?",
  itens=[
   ("Mudanças regulatórias", "Quando a empresa soube da norma nova, quem avaliou o impacto e onde está o registro?"),
   ("Fornecedores críticos", "Como vocês sabem, hoje, que cada fornecedor crítico segue autorizado e qualificado?"),
   ("Integridade de dados", "Quem alterou este resultado, quando e por quê? Mostre a trilha."),
   ("Sistemas computadorizados", "Este sistema foi validado para o uso que vocês fazem dele? Onde está o relatório?"),
   ("Desvios e CAPA", "Esta CAPA foi eficaz? Como vocês mediram, e o problema voltou?"),
   ("Treinamento", "O operador foi treinado no procedimento vigente, ou na versão anterior?"),
   ("Controle de mudanças", "Esta alteração passou por avaliação de impacto antes de ser implementada?"),
  ],
  fim="Quantas você <em>responde hoje?</em>",
  fim_sub="Salve e use como checklist da próxima reunião da Qualidade.",
  caption=f"""7 perguntas que o inspetor pode fazer em 2027:

1. Quando a empresa soube da norma nova, quem avaliou o impacto e onde está o registro?
2. Como vocês sabem, hoje, que cada fornecedor crítico segue autorizado e qualificado?
3. Quem alterou este resultado, quando e por quê?
4. Este sistema foi validado para o uso que vocês fazem dele?
5. Esta CAPA foi eficaz? Como vocês mediram?
6. O operador foi treinado no procedimento vigente?
7. Esta alteração passou por avaliação de impacto antes de ser implementada?

Conte quantas você responde hoje, com evidência na mão, sem precisar procurar.

7 de 7: parabéns, mande para a equipe como reconhecimento.
4 a 6: existe trabalho para o primeiro trimestre.
3 ou menos: vale uma conversa antes da próxima inspeção.

💬 Comente o seu número. Nós respondemos com o primeiro passo.

{TAGS_CQ} #InspeçãoSanitária #BoasPráticas #Checklist"""),

 dict(id="C7", pasta="C7_quanto-custa-descobrir-tarde", tag="Risco regulatório",
  capa="Quanto custa <em>descobrir tarde?</em>",
  capa_sub="Cinco contas que chegam quando a informação chega depois do prazo.",
  itens=[
   ("Lote no mercado", "Produto afetado por uma medida que já estava publicada. Recolher custa mais do que não ter liberado."),
   ("Linha parada", "Insumo de um fornecedor que perdeu a autorização. A produção espera a requalificação de outro."),
   ("Adequação às pressas", "Prazo de dois anos usado em seis meses: reformulação, estabilidade e rotulagem no limite."),
   ("Achado na inspeção", "A norma mudou e o procedimento não. O achado vira exigência, prazo e retrabalho."),
   ("Reputação", "O cliente e o auditor perguntam primeiro. A empresa responde depois."),
  ],
  fim="Descobrir cedo <em>custa menos.</em>",
  fim_sub="Manda para quem aprova o orçamento da Qualidade.",
  caption=f"""Quanto custa descobrir tarde uma mudança regulatória?

1. Lote no mercado: recolher custa mais do que não ter liberado.
2. Linha parada: o insumo de um fornecedor sem autorização espera a requalificação de outro.
3. Adequação às pressas: um prazo de dois anos usado em seis meses.
4. Achado na inspeção: a norma mudou e o procedimento não.
5. Reputação: o cliente e o auditor perguntam primeiro, a empresa responde depois.

Nenhuma dessas contas aparece no orçamento. Todas aparecem no resultado.

O investimento em monitoramento regulatório e em consultoria parece custo até a primeira vez que evita uma dessas cinco.

📩 Manda para quem aprova o orçamento da Qualidade.
💬 Ou comente qual dessas cinco já custou caro aí.

{TAGS_CQ} #RiscoRegulatório #GestãoDaQualidade #Orçamento2027"""),
]

# ------------------------------------------------------------------ vídeos (Shorts e Reel)
VIDEOS = [
 dict(id="YT01_2026-12-15_12h", brand="cq", tag="A pergunta do inspetor",
  title="“Quando a sua empresa soube?” <em>Você responde em 5 minutos?</em>",
  sub="Na inspeção, não basta cumprir a norma nova: é preciso provar quando ela chegou, quem avaliou e o que foi feito.",
  yt_title="A pergunta do inspetor que derruba equipes: quando a empresa soube? #Shorts"),
 dict(id="YT02_2026-12-16_12h", brand="cq", tag="Qualificação de fornecedores",
  title="Seu fornecedor perdeu a AFE ontem. <em>Quando você vai saber?</em>",
  sub="Cancelamentos e interdições saem no Diário Oficial em atos de duas linhas. Qualificação é monitoramento, não arquivo anual.",
  yt_title="Seu fornecedor perdeu a AFE: quando você vai saber? #Shorts"),
 dict(id="RL09_2026-12-17_18h", brand="cq", tag="Controle de mudanças",
  title="Uma norma muda. <em>Quantos POPs mudam junto?</em>",
  sub="Se ninguém na sua empresa responde isso em minutos, o controle de mudanças começa tarde, e a inspeção percebe.",
  yt_title="Uma norma muda: quantos POPs mudam junto? #Shorts"),
 dict(id="YT04_2026-12-18_12h", brand="radar", tag="Radar ConceitoQ",
  title="Março de 2027: o Diário Oficial <em>lido por você</em>, todo dia útil.",
  sub="Alerta do que afeta o seu segmento, os seus fornecedores e o seu CNPJ, com curadoria de especialista e link oficial.",
  yt_title="Radar ConceitoQ: o Diário Oficial lido por você, a partir de março de 2027 #Shorts"),
]

LINKEDIN = {
 "LI_2026-12-16_08h30_7-perguntas-do-inspetor.txt": """7 perguntas que o inspetor pode fazer em 2027. Quantas a sua equipe responde hoje, com evidência na mão?

1. Quando a empresa soube da norma nova, quem avaliou o impacto e onde está o registro?
2. Como vocês sabem, hoje, que cada fornecedor crítico segue autorizado e qualificado?
3. Quem alterou este resultado, quando e por quê?
4. Este sistema foi validado para o uso que vocês fazem dele?
5. Esta CAPA foi eficaz? Como vocês mediram?
6. O operador foi treinado no procedimento vigente?
7. Esta alteração passou por avaliação de impacto antes de ser implementada?

Entre indústria farmacêutica, laboratório e consultoria, vi muita equipe competente travar não por falta de cumprimento, mas por falta de evidência organizada na hora da pergunta.

A pergunta 1 é a que mais cresce em importância: com dezenas de atos da Anvisa publicados por dia útil no Diário Oficial, saber quando a empresa tomou conhecimento e o que fez com isso virou parte da conformidade.

Quantas você respondeu? Deixe o número nos comentários. Se for menos de 5, vale uma conversa antes da próxima inspeção.

#AssuntosRegulatórios #GarantiaDaQualidade #InspeçãoSanitária #BoasPráticas #ConceitoQ""",
 "LI_2026-12-18_08h30_quanto-custa-descobrir-tarde.txt": """Quanto custa descobrir tarde uma mudança regulatória?

Nenhuma destas contas aparece no orçamento da Qualidade. Todas aparecem no resultado da empresa:

1. Lote no mercado: recolher custa mais do que não ter liberado.
2. Linha parada: o insumo de um fornecedor sem autorização espera a requalificação de outro.
3. Adequação às pressas: um prazo de dois anos usado em seis meses.
4. Achado na inspeção: a norma mudou e o procedimento não.
5. Reputação: o cliente e o auditor perguntam primeiro, a empresa responde depois.

Em 23/11/2026, primeiro dia útil depois do feriado, o Diário Oficial trouxe 72 atos da Anvisa em uma única edição. Quem lê tudo à mão escolhe o que pular.

É por isso que estamos lançando o Radar ConceitoQ em março de 2027: o Diário Oficial lido todo dia útil, com curadoria de especialista, alerta do que afeta o seu segmento, os seus fornecedores e o seu CNPJ, e trilha de auditoria de cada decisão.

Estamos formando a lista de empresas fundadoras, que entram antes e ajudam a moldar o produto. Se faz sentido para a sua empresa, comente RADAR ou me chame por mensagem.

#RadarConceitoQ #AssuntosRegulatórios #ComplianceRegulatório #GestãoDaQualidade #ConceitoQ""",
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
