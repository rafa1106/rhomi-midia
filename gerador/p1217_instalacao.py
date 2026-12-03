# Quinta 17/12: OrbitaComet, instalação simples (Wi-Fi e bivolt). Carrossel 5.
from render import *

LEGENDA = """Instalar um totem na recepção pode ser mais simples do que parece.

O OrbitaComet conecta pela rede Wi-Fi e é bivolt automático: funciona em 127 V ou 220 V, sem chave para trocar. Alto-falante, sensor de presença e estrutura em aço já vêm no próprio totem, e as telas e os serviços são configurados no PHILA, em nuvem.

Fale com a gente no WhatsApp: link na bio.

#totemdeautoatendimento #gestaodefilas #recepcao #experienciadocliente #orbitacomet"""

S = [
    capa_foto("lp01b", "OrbitaComet · Instalação", "Simples de instalar,<br><em>pronto para atender.</em>", "",
              pos="62% 50%", tam="tl"),
    foto_texto("lp02b", "Wi-Fi", "Conecta pela<br><em>rede Wi-Fi.</em>",
               "Não depende de cabo de rede até o ponto<br>onde o totem vai ficar.", pos="50% 8%"),
    foto_texto("lp03b", "Bivolt automático", "Liga em 127 V<br><em>ou em 220 V.</em>",
               "O totem reconhece a tensão da tomada,<br>sem chave para trocar.", pos="50% 20%"),
    lista("Já vem no totem", "E o que mais<br><em>vem no OrbitaComet.</em>", [
        ("voz", "Alto-falante", "Para as boas-vindas por voz."),
        ("sensor-presenca", "Sensor de presença", "Percebe quem se aproxima."),
        ("inclinacao", "Tela touch de 15,6\"", "Full HD, com ajuste de inclinação."),
        ("impressora", "Impressora térmica", "Com corte automático da senha."),
        ("estrutura", "Estrutura em aço", "Firme para o uso do dia a dia."),
    ]),
    final(),
]

if __name__ == "__main__":
    for p in build(S, "p1217_instalacao"): print(p)
