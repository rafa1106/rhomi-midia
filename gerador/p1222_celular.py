# Post (ter 22/12): atendimento pelo celular (Attend). Carrossel 6.
from render import *

LEGENDA = """E quando o atendente não fica atrás de um balcão?

Com o PHILA, a fila também cabe no celular. O atendente vê as senhas na ordem certa, chama a próxima com um toque e a chamada aparece no painel da TV, com voz. Se a pessoa não aparece, um toque repete o alerta. E tudo entra na mesma gestão em tempo real.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas.

#gestaodeatendimento #gestaodefilas #experienciadocliente #atendimento #phila"""

S = [
    capa_foto("p07-chamada-2560", "PHILA · Atendimento pelo celular", "A fila inteira<br><em>na palma da mão.</em>", "",
              pos="50% 35%", phila=True),
    celular("if_attend_celular_1-chamando-claro", "A fila", "As senhas<br><em>na ordem certa.</em>",
            "Serviço, tipo de senha e<br>tempo de espera de cada<br>pessoa, direto no celular."),
    celular("if_attend_celular_2-chamando-escuro", "Chamar a próxima", "Um toque<br><em>e a TV chama.</em>",
            "A senha aparece no painel,<br>com chamada por voz.<br>Se a pessoa não vem,<br>o alerta repete a chamada."),
    celular("if_attend_celular_3-em-atendimento-escuro", "Em atendimento", "O tempo de cada<br><em>atendimento.</em>",
            "O cronômetro corre<br>enquanto a pessoa<br>é atendida. No fim,<br>é só finalizar."),
    lista("Para quem", "Para quem atende<br><em>longe do balcão.</em>", [
        ("atendente", "Sem computador por perto", "Salas, consultórios e atendimento em movimento."),
        ("voz", "O mesmo painel na TV", "A chamada aparece e é anunciada por voz."),
        ("gestao", "A mesma gestão", "Cada atendimento entra nos números em tempo real."),
        ("nuvem", "Em nuvem", "Sem servidor na empresa para manter."),
    ]),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p1222_celular"): print(p)
