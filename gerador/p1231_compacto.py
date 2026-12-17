# Quinta 31/12: OrbitaComet, design compacto em recepções pequenas e grandes. Carrossel 5.
from render import *

LEGENDA = """Nem toda recepção tem espaço sobrando para um equipamento grande.

O OrbitaComet, o totem do PHILA, tem corpo estreito e perfil enxuto: fica bem ao lado do balcão de uma recepção pequena ou na entrada de um salão amplo. A tela touch de 15,6" tem ajuste de inclinação, e a iluminação lateral pode usar as cores da sua marca.

Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas.

#totemdeautoatendimento #gestaodefilas #recepcao #experienciadocliente #orbitacomet"""



def final_alinhado():
    """final() com o logo alinhado à esquerda, junto do texto."""
    base = final()
    def f(i, n):
        return base(i, n).replace("height:64px;display:block", "height:64px;display:block;align-self:flex-start")
    return f


S = [
    capa_foto("p01-abertura-luz-1920", "OrbitaComet · Design", "Um totem que cabe<br><em>na sua recepção.</em>", "",
              pos="26% 50%", tam="tl", alt_foto=960),
    foto_texto("o05-ambiente-1-clinica-2560", "No ambiente", "Corpo estreito,<br><em>presença discreta.</em>",
               "Coluna fina e base compacta, para ficar<br>ao lado do balcão sem pesar no ambiente.", pos="97% 50%"),
    foto_texto("lp04b", "De perfil", "Tela de 15,6\"<br><em>com inclinação ajustável.</em>",
               "Touch, Full HD, na horizontal ou na vertical,<br>conforme o espaço e o uso.", pos="100% 50%"),
    foto_texto("o05-ambiente-4-salao-led-azul-2560", "Salões amplos", "E a luz mostra<br><em>onde começar.</em>",
               "A iluminação lateral, nas cores da marca,<br>ajuda quem entra a encontrar o totem.", pos="6% 50%"),
    final_alinhado(),
]

if __name__ == "__main__":
    for p in build(S, "p1231_compacto"): print(p)
