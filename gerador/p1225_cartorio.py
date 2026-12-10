# Sexta 25/12: por segmento (b) cartórios. Carrossel 7.
from render import *

LEGENDA = """No cartório, cada serviço pode ter a sua fila.

Reconhecimento de firma, autenticação e escrituras não precisam disputar o mesmo balcão. Com o PHILA, a pessoa retira a senha no totem ou pelo WhatsApp, espera sentada e é chamada no painel, com voz. A gestão acompanha em tempo real quantas pessoas aguardam em cada fila.

Salve para mostrar para a sua equipe.

Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas. Marca fictícia, criada para demonstração.

#cartorio #gestaodeatendimento #gestaodefilas #totemdeautoatendimento #phila"""


def frente(foto, lbl, titulo, corpo=""):
    """Texto em cima e a frente do totem (4:5) inteira embaixo, sem corte."""
    def f(i, n):
        return f"""<div class="s"><div class="grao"></div>
  <div class="z" style="position:absolute;left:80px;right:80px;top:150px">
    <div class="lbl">{lbl}</div>
    <div class="t tm" style="margin-top:24px">{titulo}</div>
    {f'<div class="bd" style="margin-top:22px">{corpo}</div>' if corpo else ''}
  </div>
  <div class="foto" style="left:284px;top:560px;width:512px;height:640px"><img src="{img(foto)}"></div>
  {rod(i, n)}</div>"""
    return f


def capa_escura(*a, **k):
    """capa_foto com o degradê de baixo mais alto, para o texto ler bem sobre o piso claro."""
    base = capa_foto(*a, **k)
    def f(i, n):
        return base(i, n).replace("top:780px;height:420px", "top:480px;height:720px")
    return f


S = [
    capa_escura("a06-cartorio-cena-b", "PHILA · Cartórios", "No cartório,<br>cada serviço<br><em>na sua fila.</em>", "",
              pos="100% 40%", alt_foto=1200, phila=True),
    lista("Filas", "Cada atendimento<br><em>na fila certa.</em>", [
        ("fila", "Filas por serviço", "Firma, autenticação, escrituras: cada uma na sua."),
        ("prioridade", "Prioridades", "Preferenciais chamados na ordem definida no sistema."),
        ("senha", "Tipos de senha", "Cada tipo com a sua regra, sem depender de memória."),
        ("atendente", "Por guichê", "Cada atendente chama a próxima senha no seu painel."),
    ]),
    foto_texto("p04-senha-impressa-2560", "Senha", "No totem<br><em>ou pelo WhatsApp.</em>",
               "A pessoa escolhe o serviço e já sabe<br>que está na fila.", pos="50% 45%"),
    texto("Chamada", "Chamada no painel,<br><em>com alerta e voz.</em>",
          "A senha aparece na TV da recepção e é anunciada.<br>Quem espera fica sentado até a sua vez."),
    foto_texto("p11-gestao-painel-1920", "Gestão", "Quantos esperam,<br><em>em tempo real.</em>",
               "Por fila, por serviço e por atendente,<br>no computador ou no celular.", pos="50% 50%"),
    frente("frente_26-cartorio", "O totem do PHILA", "O OrbitaComet<br><em>com a cara do cartório.</em>",
           "Frente personalizada e iluminação<br>nas cores da marca."),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p1225_cartorio"): print(p)
