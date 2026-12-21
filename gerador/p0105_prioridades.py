# Terça 05/01: PHILA, filas e prioridades. Carrossel 7.
from render import *

LEGENDA = """Quem é o próximo: quem chegou antes ou quem tem prioridade?

Quando essa resposta depende da memória de quem está no balcão, a espera vira motivo de discussão. No PHILA, cada serviço tem a sua fila e cada tipo de senha, como normal, preferencial e idoso +80, segue a prioridade definida no sistema. O atendente só chama a próxima.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas.

#gestaodefilas #gestaodeatendimento #atendimentopreferencial #experienciadocliente #phila"""


def recorte(foto, lbl, titulo, corpo, x, y, larg_px, alt=560):
    """Trecho de uma captura numa moldura escura: (x, y) e largura do recorte em pixels da imagem original."""
    from PIL import Image
    def f(i, n):
        uri = img(foto)
        iw, ih = Image.open(next(IMG.glob(foto + ".*"))).size
        k = 892 / larg_px
        return f"""<div class="s"><div class="grao"></div>
  <div class="z" style="position:absolute;left:80px;right:80px;top:150px;bottom:140px;display:flex;flex-direction:column">
    <div class="lbl">{lbl}</div>
    <div class="t tm" style="margin-top:24px">{titulo}</div>
    <div class="bd" style="margin-top:22px">{corpo}</div>
    <div style="flex:1;display:flex;align-items:center;justify-content:center;margin-top:40px">
      <div class="bez" style="position:relative;width:920px;height:{alt}px"><div style="position:relative;width:100%;height:100%;overflow:hidden;border-radius:10px">
        <img src="{uri}" style="position:absolute;left:{-x*k}px;top:{-y*k}px;width:{iw*k}px;height:{ih*k}px;max-width:none;border-radius:0"></div></div>
    </div>
  </div>{rod(i, n)}</div>"""
    return f


def senha_explicada():
    """A senha EP032 aberta em três partes: serviço, tipo e ordem."""
    def parte(txt, tit, desc, larg):
        return (f'<div style="width:{larg}px"><div class="num" style="font-size:210px;letter-spacing:-.02em">{txt}</div>'
                f'<div class="fio" style="margin-top:26px;width:{larg-50}px;opacity:.55"></div>'
                f'<div class="t" style="font-size:36px;font-weight:400;margin-top:30px">{tit}</div>'
                f'<div class="bd" style="font-size:28px;margin-top:8px">{desc}</div></div>')
    return html_livre(f"""
  <div class="z" style="position:absolute;left:80px;right:80px;top:150px">
    <div class="lbl">A senha</div>
    <div class="t tm" style="margin-top:24px">A própria senha<br><em>já diz a fila.</em></div>
    <div class="bd" style="margin-top:22px">Serviço, tipo e número, no mesmo código.<br>Um exemplo de uma clínica:</div>
    <div style="display:flex;margin-top:175px">
      {parte("E", "Serviço", "Exames", 230)}{parte("P", "Tipo", "Preferencial", 250)}{parte("032", "Número", "Ordem de emissão", 440)}
    </div>
  </div>""")


S = [
    capa_foto("a01-aplicacoes-abertura-2560", "PHILA · Filas e prioridades", "Quem é<br><em>o próximo da fila?</em>", "",
              pos="100% 50%", phila=True, alt_foto=900),
    recorte("p14-navegador-2-tipo", "Tipo de senha", "Normal, preferencial<br><em>ou idoso +80.</em>",
            "O tipo é escolhido na emissão da senha,<br>depois do serviço.", 440, 190, 1320, 410),
    senha_explicada(),
    recorte("p14-atendente-1-pronto", "A fila", "O sistema aplica<br><em>a prioridade.</em>",
            "A ordem segue a regra de cada tipo de senha.<br>O atendente só chama a próxima.", 390, 125, 880, 573),
    foto_texto("h06-jornada-4-atendimento-1365", "Exceções", "Alguém precisa<br><em>passar na frente?</em>",
               "O atendente também pode chamar uma senha<br>fora da ordem, direto no painel.", pos="60% 50%"),
    recorte("p14-gestao-1-visao-geral", "Gestão", "Quem espera,<br><em>por serviço e por tipo.</em>",
            "Normal, preferencial e idoso +80,<br>em tempo real.", 890, 210, 765, 410),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p0105_prioridades"): print(p)
