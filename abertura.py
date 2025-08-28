import pygame            # importa a biblioteca pygame (janela, imagem, som, etc.)
import sys             # importa sys para encerrar o programa com sys.exit()

# Inicializa o pygame e o som
pygame.init()            # initializa todos os módulos principais do pygame
pygame.mixer.init()      # liga o sistema de áudio do pygame


# Configura a janela
largura, altura = 700, 600                          # define largura e altura da janela
tela = pygame.display.set_mode((largura, altura))   # cria a janela com esse tamanho
pygame.display.set_caption("Animação Fade-in Logo CETAM")  # define o título da janela

# Carrega a logo (coloque o nome do qrquivo e o formato ex foto.jpg na mesma pasta do código)
logo = pygame.image.load("cetam.png").convert_alpha()  # carrega a imagem com canal image (transparência)
logo = pygame.transform.scale(logo, (600, 500))        # redimensiona a logo para 000x000 pixels, define o tamanho da imagem

# Centraliza a logo
pos_x = (largura - logo.get_width()) // 2    # calcula posição X para centralizar
pos_y = (altura - logo.get_height()) // 2    # calcula posição Y para centralizar

#largura → é a largura da tela (a janela que você criou no pygame.display.set_mode).
#altura → é a altura da tela.
#logo.get_width() → pega a largura da imagem da logo.
#logo.get_height() → pega a altura da imagem da logo.
#// 2 → divide esse espaço por 2, colocando metade de cada lado.
#Assim, a logo fica exatamente no centro no eixo X (horizontal).

# Define cores
preto = (0, 0, 0)                             # cor preta (fundo)
branco = (255, 255, 255)                      # cor branca (texto)
'''
A definição de cores funciona com o RGB (Red, Green, Blue).
Cada cor é formada por três números: R (vermelho), G (verde), B (azul).
Cada valor pode ir de 0 a 255.
Exemplo:
(255, 0, 0) → vermelho
(0, 255, 0) → verde
(0, 0, 255) → azul
(0, 0, 0) → preto
(255, 255, 255) → branco
(127, 127, 127) → cinza
'''

# Configura fonte e texto do cabeçalho
pygame.font.init()                                                    # inicia o modulo das fontes
fonte_cabecalho = pygame.font.SysFont('AComic Sans MS', 36)           # escolhe uma fonte e o tamanho ,
texto_cabecalho = fonte_cabecalho.render(                             # "renderiza" o texto em uma imagem quer dizer que ele suaviza os pixel tirando o efeito de escada
    "Cada linha de código é um passo para o futuro!", True, branco)  # o texto, anti-alias (True para suavizar), cor do texto
'''
O que é antialiasing?
Quando você desenha letras no computador, elas são feitas de quadradinhos (pixels).
Sem tratamento, as bordas das letras ficam serrilhadas (com degraus).
O antialiasing é uma técnica que suaviza essas bordas, deixando o texto mais bonito e fácil de ler.
# Calcula posição do cabeçalho (logo abaixo da logo)
'''
cabecalho_x = (largura - texto_cabecalho.get_width()) // 2   # centraliza o texto na horizontal
cabecalho_y = pos_y + logo.get_height() + 20                 # 20 pixels abaixo da parte de baixo da logo

#  Carrega e toca o MP3 de abertura
try:
    pygame.mixer.music.load("hellou.mp3")  # carrega o arquivo de música (precisa estar na pasta)
    pygame.mixer.music.play()                # começa a tocar a música
except pygame.error as e:
    print("Erro ao carregar o MP3:", e)      # se der problema ao carregar/tocar, mostra o erro no console

# Função para mostrar a logo com efeito fade-in (aparecer aos poucos)
def mostrar_logo_fade_in():
    for alpha in range(0, 256, 5):           # alpha vai de 0 (invisível) até 255 (visível) de 5 em 5
        tela.fill(preto)                      # pinta o fundo de preto a cada frame

        logo.set_alpha(alpha)                 # aplica a transparência atual na logo
        tela.blit(logo, (pos_x, pos_y))       # desenha a logo na tela

        tela.blit(texto_cabecalho, (cabecalho_x, cabecalho_y))  # desenha o texto abaixo da logo

        pygame.display.flip()                 # atualiza a tela para mostrar as mudanças
        pygame.time.delay(50)                 # espera 50 ms (controla a velocidade do fade)

# Loop principal
rodando = True             # variável de controle para manter o programa rodando
mostrar_logo_fade_in()     # chama a função que faz o efeito de fade-in

# Mantém a tela aberta até o MP3 terminar ou o usuário fechar a janela
def rodar_abertura():

    while rodando:
        for evento in pygame.event.get():      # pega os eventos (mouse, teclado, fechar janela)
            if evento.type == pygame.QUIT:     # se clicou no X da janela...
             rodando = False                # ...paramos o loop
        if not pygame.mixer.music.get_busy():  # se a música não está mais tocando...
            rodando = False                    # ...paramos o loop (encerra a abertura)



pygame.quit()   # desliga todos os módulos do pygame
sys.exit()      # sai do programa de forma segura
