# Sexta 01/01: atendimento na prática (c), Rhomi: como funciona a implantação do PHILA. Carrossel 7.
from render import *

LEGENDA = """Trocar o sistema de senhas parece complicado. Com um passo de cada vez, não precisa ser.

Antes de qualquer tela, vem a conversa sobre como a sua recepção funciona hoje. Dela saem os serviços, as filas e as prioridades que vão para o PHILA. Depois, cada equipamento ocupa o seu lugar e a gestão passa a enxergar o atendimento em tempo real.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas. Marca fictícia, criada para demonstração.

#gestaodeatendimento #gestaodefilas #recepcao #experienciadocliente #phila"""



def tela_aproximada(*a, escala=1.4, origem="50% 42%", **k):
    """tela() com a captura aproximada no ponto que interessa."""
    base = tela(*a, **k)
    def f(i, n):
        return base(i, n).replace("object-position:top left;border-radius:0",
                                  f"object-position:top left;border-radius:0;transform:scale({escala});transform-origin:{origem}")
    return f


def foto_inteira(*a, **k):
    """foto_texto() com a foto em 16:9, sem cortar as laterais."""
    base = foto_texto(*a, **k)
    def f(i, n):
        return base(i, n).replace("position:relative;flex:1;", "position:relative;flex:0 0 518px;")
    return f


S = [
    capa_foto("h06-jornada-1-chegada-2560", "Como funciona a implantação", "Como o PHILA chega<br><em>à sua recepção.</em>", "",
              pos="88% 50%", tam="tl", phila=True),
    texto("Passo 1 · Conversa", "Entender como<br><em>você atende hoje.</em>",
          "Quais serviços existem, quem tem prioridade,<br>por onde as pessoas entram e onde esperam.", num="01"),
    tela_aproximada("p14-navegador-1-servico", "Passo 2 · Filas", "Seus serviços viram<br><em>filas no sistema.</em>",
         "Cada serviço com a sua fila, os seus tipos<br>de senha e as suas prioridades.", alt=586),
    foto_inteira("p04-senha-tela-2560", "Passo 3 · Identidade", "Telas, cores e voz<br><em>com a sua marca.</em>",
               "O que o cliente vê e ouve segue a sua identidade.<br>A senha também leva o seu logo.", topo_txt=220),
    lista("Passo 4 · Equipamentos", "Cada peça<br><em>no seu lugar.</em>", [
        ("tela-touch", "Totem na entrada", "O OrbitaComet, com Wi-Fi e bivolt automático."),
        ("painel", "Painel na TV", "Chama a senha com alerta sonoro e voz."),
        ("atendente", "Painel do atendente", "No computador ou no celular."),
        ("nuvem", "Sistema em nuvem", "Gestão de onde você estiver."),
    ]),
    tela("p11-gestao-visao-geral-1920", "Passo 5 · Gestão", "E você acompanha<br><em>em tempo real.</em>",
         "Quem espera, quem atende e como está<br>cada serviço, em uma só tela."),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p0101_implantacao"): print(p)
