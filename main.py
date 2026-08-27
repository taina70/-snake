import pygame
import random

pygame.init()
##setando texto
pygame.display.set_caption("Jogo teste ")

largula, altura = 1200, 800
##setando largura e altura

tela = pygame.display.set_mode((largula, altura))

#tic
relogio = pygame.time.Clock()

##setando cores
preta = (0, 0, 0)
branca = (255, 255, 255)
vermelha = (255, 0, 0)
verde = (0, 255, 0)

# parametros da cobrinha

tamanho_quadrado = 20

velocidade_jogo= 15

# inicia no 0 e 
# eixo x para direita o x vai diminuindo
# eixo y para direita o y vai diminuindo

def gerar_comida ():
    comida_x = round(random.randrange(0, largula - tamanho_quadrado)/20.0 ) * 20.0
    comida_y = round(random.randrange(0, altura - tamanho_quadrado)/20.0 ) * 20.0

    return comida_x, comida_y

def desenhar_comida(tamanho, comida_x,comida_y ):
    pygame.draw.rect(tela, verde, [comida_x,comida_y, tamanho, tamanho])

def desenhar_cobra(tamanho, pixels):
    for pixel in pixels:
        pygame.draw.rect(tela, branca, [pixel[0], pixel[1], tamanho, tamanho])

def desenhar_pontuacao(pontuacao):
    font = pygame.font.SysFont("Helvetica", 30)
    texto = font.render(f"Pontos: {pontuacao}", True, vermelha)
    tela.blit(texto, [1,1])

def selecionar_velocidade(tecla, velocidade_x, velocidade_y):
    if tecla == pygame.K_DOWN:
        velocidade_x = 0
        velocidade_y = tamanho_quadrado

    elif tecla == pygame.K_UP:
        velocidade_x = 0
        velocidade_y = -tamanho_quadrado

    elif tecla == pygame.K_RIGHT:
            velocidade_x = tamanho_quadrado
            velocidade_y = 0

    elif tecla == pygame.K_LEFT:
            velocidade_x = -tamanho_quadrado
            velocidade_y = 0

    return velocidade_x, velocidade_y


def rodar_jogo():
    fim_jogo = False
    #velocidade
    x = largula /2
    y = altura /2

    velocidade_x= 0
    velocidade_y= 0
    tamanho_cobra = 1
    pixels = []

    comida_x, comida_y = gerar_comida()

#interações do usuarios
    while not fim_jogo:
        #desenha tela
        tela.fill(preta)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            elif evento.type == pygame.KEYDOWN:
                velocidade_x, velocidade_y = selecionar_velocidade(evento.key, velocidade_x,velocidade_y)
            # elif evento.type == 

        x += velocidade_x
        y += velocidade_y
        #desenha comida
        if x < 0 or x >= largula or y < 0 or y >= altura:
            fim_jogo = True
      

        #desenha cobra
        pixels.append([x, y])
        if len(pixels) > tamanho_cobra:
            del pixels[0]

        for pixel in pixels[:-1]:
            if pixel == [x,y]:
                fim_jogo =True

        desenhar_comida(tamanho_quadrado, comida_x, comida_y)

        desenhar_cobra(tamanho_quadrado, pixels)

        #desenha pontos
        desenhar_pontuacao(tamanho_cobra - 1)
        if x == comida_x and y == comida_y:
            tamanho_cobra += 1
            comida_x, comida_y = gerar_comida()

        pygame.display.update()


        relogio.tick(velocidade_jogo)

    pygame.quit()

rodar_jogo()
#criar um loop infinito
