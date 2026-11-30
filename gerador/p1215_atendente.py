# Post (ter 15/12): painel do atendente. Carrossel 7.
from render import *

LEGENDA = """No guichê, o atendimento inteiro cabe numa tela só.

No painel do atendente do PHILA, a fila já aparece na ordem certa, com as prioridades de cada serviço. Um clique chama a próxima senha na TV. E, quando a rotina foge do roteiro, dá para chamar fora da ordem, alertar de novo, marcar quem não compareceu ou pausar.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas.

#gestaodeatendimento #gestaodefilas #experienciadocliente #atendimento #phila"""

S = [
    capa_foto("p15-pilar-organizacao-1800", "PHILA · Painel do atendente", "O guichê inteiro<br><em>numa tela só.</em>", "",
              pos="60% 40%", phila=True),
    tela("p14-atendente-1-pronto", "A fila", "A próxima senha,<br><em>já na ordem certa.</em>",
         "Serviço, tipo de senha e tempo de espera<br>de cada pessoa, com as prioridades.", zoom=1.3),
    tela("p14-atendente-2-chamando-nr004", "Chamar a próxima", "Um clique<br><em>e o painel chama.</em>",
         "A senha e o guichê aparecem na TV,<br>com alerta sonoro e chamada por voz.", zoom=1.7, pos="100% 0;margin-left:-70%"),
    lista("Outras ações", "Quando a rotina<br><em>foge do roteiro.</em>", [
        ("prioridade", "Chamar fora da ordem", "Para quem precisa passar na frente."),
        ("voz", "Alertar de novo", "Repete a chamada no painel da TV."),
        ("atendente", "Não compareceu", "Registra a ausência e segue a fila."),
        ("relogio", "Pausar", "Para um intervalo do atendente."),
        ("fechar", "Cancelar", "Tira a senha da fila."),
    ]),
    tela("p14-atendente-3-em-atendimento-nr004", "Em atendimento", "O tempo de cada<br><em>atendimento, na tela.</em>",
         "O cronômetro corre enquanto a pessoa é atendida.", zoom=2.5),
    tela("p14-atendente-2-chamando-nr004", "No próprio painel", "Os números do dia<br><em>ao lado da fila.</em>",
         "Atendimentos finalizados, pessoas na fila<br>e tempo médio de atendimento.", zoom=1.72, pos="0 0;margin-top:-12%"),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p1215_atendente"): print(p)
