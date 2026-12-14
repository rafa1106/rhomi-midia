# Post (ter 29/12): senha pelo WhatsApp, sem papel. Carrossel 6.
from render import *

LEGENDA = """A senha pode chegar no celular do cliente, sem papel.

Com o PHILA, o cliente pede a senha numa conversa de WhatsApp, escolhe o serviço e já recebe a posição na fila e o tempo estimado. Se a senha sai na recepção, ela também pode ir direto para o WhatsApp. Na hora da chamada, a mensagem avisa a senha e o guichê, junto com o painel da TV.

Salve para mostrar para a sua equipe.
Fale com a gente no WhatsApp: link na bio.

Imagens ilustrativas. Marca fictícia, criada para demonstração.

#gestaodeatendimento #gestaodefilas #experienciadocliente #atendimento #phila"""

S = [
    capa_foto("p16-emissao-whatsapp", "PHILA · Senha pelo WhatsApp", "A senha chega<br><em>no celular.</em>", "",
              pos="50% 30%", phila=True),
    celular("p14-whatsapp-emissao-en049", "Pedir a senha", "Uma conversa<br><em>e a senha sai.</em>",
            "O cliente manda<br>uma mensagem, escolhe<br>o serviço e recebe<br>a senha na hora."),
    celular("if_whatsapp_conversa_2", "Na recepção", "Também a partir<br><em>do balcão.</em>",
            "A senha gerada na<br>recepção pode seguir<br>para o WhatsApp,<br>com a posição na fila<br>e o tempo estimado."),
    celular("p14-whatsapp-acompanhamento-cn023", "A chamada", "Senha e guichê,<br><em>na hora certa.</em>",
            "A mensagem chega<br>junto com a chamada<br>no painel da TV."),
    lista("Sem papel", "O que muda<br><em>para quem espera.</em>", [
        ("senha", "Nada para perder", "A senha fica guardada na conversa."),
        ("fila", "A fila à vista", "Posição e tempo estimado, no celular."),
        ("mensagem", "No app que já usa", "Tudo pelo WhatsApp do próprio cliente."),
        ("voz", "Na mesma hora", "A mensagem chega quando a TV chama."),
    ]),
    final(phila=True),
]

if __name__ == "__main__":
    for p in build(S, "p1229_whatsapp"): print(p)
