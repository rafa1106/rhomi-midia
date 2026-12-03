# Sexta 18/12: atendimento na prática (a), ideias para organizar a espera. Carrossel 7.
from render import *

LEGENDA = """Uma espera tranquila começa antes de o cliente se sentar.

A forma de emitir a senha, organizar as filas e chamar cada pessoa muda a sensação de quem espera e o trabalho de quem atende. São ajustes simples, e todos cabem no PHILA, com o totem OrbitaComet na entrada.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas. Marca fictícia, criada para demonstração.

#gestaodeatendimento #gestaodefilas #recepcao #experienciadocliente #saladeespera"""

S = [
    capa_foto("p15-pilar-experiencia-1800", "Atendimento na prática", "5 ideias para<br>a espera ficar<br><em>mais tranquila.</em>", "",
              pos="50% 45%", tam="tl"),
    foto_texto("p04-senha-impressa-2560", "Ideia 1 · Na entrada", "A senha sai<br><em>logo na chegada.</em>",
               "Quem chega não precisa esperar alguém livre<br>no balcão só para pegar a senha.", pos="50% 40%"),
    texto("Ideia 2 · Filas", "Cada serviço<br><em>na sua fila.</em>",
          "E as prioridades seguem sempre a mesma regra,<br>para preferenciais e idosos, sem depender<br>de quem está atendendo.", num="02"),
    tela("p14-painel-tv-chamada-nr004", "Ideia 3 · Chamada", "Senha na TV<br><em>e chamada por voz.</em>",
         "Ninguém precisa voltar ao balcão<br>para perguntar se já foi chamado."),
    celular("p14-whatsapp-acompanhamento-cn023", "Ideia 4 · No celular", "A fila<br><em>no WhatsApp.</em>",
            "O cliente vê a posição<br>na fila e é chamado<br>no próprio celular."),
    foto_texto("p15-pilar-inteligencia-1800", "Ideia 5 · Gestão", "Saber quanto<br><em>cada um esperou.</em>",
               "Com a espera medida, fica mais fácil ajustar<br>a equipe nos horários de pico.", pos="50% 45%"),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p1218_espera"): print(p)
