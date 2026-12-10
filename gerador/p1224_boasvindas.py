# Quinta 24/12: OrbitaComet, boas-vindas por voz com sensor de presença. Post único.
from render import *

LEGENDA = """Quem se aproxima do totem é recebido por voz.

O OrbitaComet tem sensor de presença e alto-falante: quando alguém chega perto, ele dá as boas-vindas por voz. Para quem entra pela primeira vez, fica claro onde o atendimento começa, sem precisar perguntar no balcão.

É um jeito simples de a recepção parecer atenta desde o primeiro passo, mesmo nos horários de mais movimento.

Fale com a gente no WhatsApp: link na bio.

#totemdeautoatendimento #experienciadocliente #gestaodefilas #recepcao #orbitacomet"""

S = [unico("o02-abertura-tela-preta-2560", "OrbitaComet · boas-vindas por voz",
           "Quem chega perto<br><em>é bem recebido.</em>", pos="58% 50%")]

if __name__ == "__main__":
    for p in build(S, "p1224_boasvindas"): print(p)
