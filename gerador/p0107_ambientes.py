# Quinta 07/01: OrbitaComet, o totem em ambientes de cada segmento. Post único (mosaico 2x2).
from render import *

LEGENDA = """O mesmo totem combina com recepções bem diferentes.

Num órgão público, num laboratório, numa instituição de ensino ou numa clínica, o OrbitaComet fica na entrada e organiza a chegada: a pessoa toca na tela, escolhe o serviço e sai com a senha. A frente e a iluminação RGB podem seguir as cores de cada marca, e a tela pode ficar na horizontal ou na vertical.

Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas.

#totemdeautoatendimento #gestaodefilas #experienciadocliente #recepcao #orbitacomet"""

AMB = [("h09-segmento-orgao-publico-3x2-1500", "Órgão público", "28% 50%"),
       ("h10-segmento-laboratorio-3x2-1500", "Laboratório", "62% 50%"),
       ("h11-segmento-ensino-3x2-1500", "Ensino", "62% 50%"),
       ("h09-segmento-clinica-3x2-1500", "Clínica", "55% 50%")]


def mosaico(lbl, titulo, ambientes, tam="tl"):
    """Post único: título no alto e mosaico 2x2 de ambientes com legenda curta em cada foto."""
    def f(i, n):
        gw, gh, gap, x0, y0 = 450, 330, 20, 80, 560
        tiles = ""
        for j, (foto, nome, pos) in enumerate(ambientes):
            x = x0 + (j % 2) * (gw + gap); y = y0 + (j // 2) * (gh + gap)
            tiles += (f'<div class="foto" style="left:{x}px;top:{y}px;width:{gw}px;height:{gh}px;border-radius:24px">'
                      f'<img src="{img(foto)}" style="object-position:{pos}">'
                      f'<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(180deg,transparent,rgba(12,12,14,.78))"></div>'
                      f'<div class="chip" style="position:absolute;left:20px;bottom:20px;font-size:22px;padding:10px 20px">{nome}</div></div>')
        return f"""<div class="s"><div class="grao"></div>
  <div class="z" style="position:absolute;left:80px;top:72px">{logo(42)}</div>
  <div class="z" style="position:absolute;left:80px;right:80px;top:236px">
    <div class="lbl">{lbl}</div>
    <div class="t {tam}" style="margin-top:26px">{titulo}</div>
  </div>{tiles}
  <div class="z pq" style="position:absolute;left:80px;right:80px;bottom:52px;font-size:22px">Imagens ilustrativas</div></div>"""
    return f


S = [mosaico("OrbitaComet · ambientes", "O mesmo totem,<br><em>recepções diferentes.</em>", AMB)]

if __name__ == "__main__":
    for p in build(S, "p0107_ambientes"): print(p)
