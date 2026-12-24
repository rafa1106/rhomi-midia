# Sexta 08/01: atendimento na prática (a), 5 perguntas para organizar a recepção. Carrossel 7.
from render import *

LEGENDA = """Antes de mudar a recepção, vale responder cinco perguntas.

Elas mostram onde a espera começa: na chegada, na fila errada, na prioridade que muda de um turno para outro ou na chamada que ninguém ouviu. Com as respostas em mãos, fica mais fácil decidir como a sua recepção deve funcionar e o que o sistema de senhas precisa fazer.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas. Marca fictícia, criada para demonstração.

#gestaodeatendimento #gestaodefilas #recepcao #experienciadocliente #atendimentoaocliente"""

S = [
    capa_foto("p07-chamada-antes-2560", "Atendimento na prática", "5 perguntas<br>para organizar<br><em>a sua recepção.</em>", "",
              pos="40% 50%", tam="tl"),
    texto("Pergunta 1 · Chegada", "Onde o cliente<br><em>pega a senha?</em>",
          "Se a resposta é “no balcão”, a fila começa<br>antes mesmo do atendimento.", num="01"),
    tela("p14-totem-escolha-do-servico", "Pergunta 2 · Serviços", "Quantos tipos<br><em>de atendimento existem?</em>",
         "Cada serviço pode ter a sua fila. Assim,<br>ninguém espera na fila errada.", pos="100% 50%", zoom=1.0),
    texto("Pergunta 3 · Prioridades", "Quem tem prioridade<br><em>e quem decide?</em>",
          "Com a regra no sistema, preferenciais e idosos<br>são chamados do mesmo jeito em todos os turnos.", num="03"),
    foto_texto("p06-comunicacao-foto-2560", "Pergunta 4 · Chamada", "Como o cliente sabe<br><em>que chegou a vez dele?</em>",
               "Painel na TV com voz ou aviso no WhatsApp:<br>ninguém precisa perguntar no balcão.", pos="62% 45%"),
    texto("Pergunta 5 · Gestão", "Quanto tempo<br><em>se esperou ontem?</em>",
          "Com essa resposta, fica mais fácil decidir<br>quantos guichês abrir em cada horário.", num="05"),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p0108_perguntas"): print(p)
