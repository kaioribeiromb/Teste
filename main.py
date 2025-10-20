import pygame
import random
from config import *
from utils.funcoes_auxiliares import (
    desenhar_grade, criar_galinhas, criar_galinha_tofraco, criar_raposas, nova_geracao,
    gerar_comida
)
from utils.comida import desenhar_comida
from Entidades.pintinho import Pintinho
from Entidades.pintinho_tofraco import PintinhoToFraco
from Entidades.ovo import Ovo
from utils.hitbox_mapa import obstaculos
from utils.image import *

# ---------| MAIN |---------
def main():
    # Inicializa o pygame
    pygame.init()
    # Define o tamanho da janela do jogo
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    # Define o título da janela
    pygame.display.set_caption("Simulador: Raposas e Galinhas")
    # Cria um relógio para controlar a taxa de frames por segundo
    relogio = pygame.time.Clock()

    # Inicializa variáveis para contagem de turnos e gerações
    turnos = 0
    geracao = 1

    # Cria as entidades iniciais (galinhas simples, galinhas "tofraco", raposas e comida)
    galinhas = criar_galinhas(qt_galinhas, imagem_galinha, obstaculos)
    galinhas_tofraco = criar_galinha_tofraco(qt_galinhas_tofraco, imagem_galinha_tofraco, obstaculos)
    raposas = criar_raposas(qt_raposas, imagem_raposa, obstaculos)
    comida_mapa = gerar_comida(qt_comida_inicial, obstaculos)

    # Listas para armazenar ovos, pintinhos, pintinhos tofraco e raposas eliminadas
    ovos = []
    ovos_tofraco = []
    pintinhos = []
    pintinhos_tofraco = []
    raposas_eliminadas = []

    # Contador para controlar o tempo entre gerações de comida
    contador_gerar_comida = 0

    # Flags de controle do jogo
    executando = True
    pause = False
    avancar_geracao = False
    mostrando_ranking = False

    # Inicializa fonte para desenhar textos na tela
    pygame.font.init()
    fonte = pygame.font.SysFont(None, 30)

    # Guarda a quantidade inicial de galinhas para exibição
    qt_galinha = qt_galinhas
    qt_galinha_tofraco = qt_galinhas_tofraco

    # Loop principal do jogo
    while executando:
        # Processa eventos do pygame, como fechar a janela ou pressionar teclas
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                executando = False
            elif turnos == 2000: # Exibe ranking após 2000 turnos
                # Preenche a tela com preto para exibir o ranking
                tela.fill((0, 0, 0))

                # Renderiza e desenha o título do ranking
                texto_titulo = fonte.render(f"Ranking melhor(es) raposa(s)", True, (255, 255, 255))
                tela.blit(texto_titulo, (50, 50))

                # Ordena as raposas pelo fitness (tempo de vida)
                raposas_ordenadas = sorted(raposas_para_ranking, key=lambda r: r.fitness, reverse=True)
                j = 0  # Contador para pular raposas com fitness baixo na numeração

                # Itera pelas raposas para mostrar no ranking
                for i, raposa in enumerate(raposas_ordenadas[:qt_raposas], start=1):
                    if raposa.fitness >= 1000:
                        y1 = 30 + 60 * (i - j)  # Posição vertical para o texto 1
                        y2 = y1 + 30            # Posição vertical para o texto 2

                        # Texto com nome e fitness da raposa
                        texto_raposa = fonte.render(
                            f"Raposa {i - j} - Tempo de vida: {raposa.fitness} rounds",
                            True,
                            (255, 255, 255)
                        )
                        # Texto com os genes da raposa
                        texto_raposa2 = fonte.render(
                            f"risco_competicao: {raposa.genes[0]:.2f} , persistencia_alvo: {raposa.genes[1]} , peso_cluster: {raposa.genes[2]:.2f} , impulsividade: {raposa.genes[3]:.2f}",
                            True,
                            (255, 255, 255)
                        )
                        # Desenha os textos na tela
                        tela.blit(texto_raposa, (50, y1))
                        tela.blit(texto_raposa2, (50, y2))
                    else:
                        j += 1  # Incrementa para ajustar a numeração ao ignorar raposas fracas

                # Encerra a execução após mostrar ranking
                executando = False
            elif evento.type == pygame.KEYDOWN:  # Tratamento de teclas pressionadas
                if evento.key == pygame.K_SPACE: # Espaço para pausar ou continuar o jogo
                    pause = not pause
                elif evento.key == pygame.K_RETURN: # Enter para avançar geração ou sair do ranking
                    if mostrando_ranking:
                        # Ordena as raposas para o ranking
                        raposas_ordenadas = sorted(raposas_para_ranking, key=lambda r: r.fitness, reverse=True)
                        mostrando_ranking = False  # Sai da tela de ranking

                        # Gera novas quantidades de galinhas aleatórias para a nova geração
                        qt_galinha_tofraco = random.randint(1, 35)
                        qt_galinha = random.randint(1, 35)

                        # Cria nova geração de raposas com base no ranking anterior
                        raposas = nova_geracao(qt_raposas, imagem_raposa, obstaculos, raposas_ordenadas)
                        galinhas = criar_galinhas(qt_galinha, imagem_galinha, obstaculos)
                        galinhas_tofraco = criar_galinha_tofraco(qt_galinha_tofraco, imagem_galinha_tofraco, obstaculos)
                        comida_mapa = gerar_comida(qt_comida_inicial, obstaculos)

                        # Limpa listas de ovos, pintinhos e raposas eliminadas para a nova geração
                        ovos.clear()
                        ovos_tofraco.clear()
                        pintinhos.clear()
                        pintinhos_tofraco.clear()
                        raposas_eliminadas.clear()

                        avancar_geracao = False
                        geracao += 1
                        turnos = 0
                    else:
                        # Se não estiver no ranking, apenas avança para a próxima geração
                        avancar_geracao = True
                elif evento.key == pygame.K_BACKSPACE: # Backspace para sair do jogo
                    executando = False

        # Se estiver mostrando ranking, exibe somente o ranking e espera Enter para continuar
        if mostrando_ranking:
            tela.fill((0, 0, 0))  # Preenche fundo preto

            # Desenha título do ranking com número da geração
            texto_titulo = fonte.render(f"Ranking das melhores raposas - Geração {geracao}", True, (255, 255, 255))
            tela.blit(texto_titulo, (50, 50))

            # Ordena as raposas pelo fitness
            raposas_ordenadas = sorted(raposas_para_ranking, key=lambda r: r.fitness, reverse=True)

            # Exibe as top raposas no ranking
            for i, raposa in enumerate(raposas_ordenadas[:qt_raposas], start=1):
                y1 = 30 + 60 * i
                y2 = y1 + 30

                # Texto com nome e fitness da raposa
                texto_raposa = fonte.render(f"Raposa {i} - Tempo de vida: {raposa.fitness} rounds", True, (255, 255, 255))

                # Texto com genes da raposa
                texto_raposa2 = fonte.render(
                    f"risco_competicao: {raposa.genes[0]:.2f} , persistencia_alvo: {raposa.genes[1]} , peso_cluster: {raposa.genes[2]:.2f} , impulsividade: {raposa.genes[3]:.2f}",
                    True,
                    (255, 255, 255)
                )

                # Desenha textos na tela
                tela.blit(texto_raposa, (50, y1))
                tela.blit(texto_raposa2, (50, y2))

            # Instrução para o usuário iniciar a próxima geração
            texto_instrucao = fonte.render("Pressione ENTER para iniciar a próxima geração", True, (255, 255, 255))
            tela.blit(texto_instrucao, (50, ALTURA_TELA - 50))

            # Atualiza a tela e mantém taxa de frames
            pygame.display.flip()
            relogio.tick(FPS)

            # Pula o restante do loop para não atualizar a lógica do jogo enquanto mostra ranking
            continue

        # Desenha o fundo da imagem de cenário do jogo
        tela.blit(imagem_fundo, (1, 0))

        # Cria textos informativos para tela (turnos, geração, quantidade inicial de galinhas)
        texto_turnos = fonte.render(f"TURNOS: {turnos}", True, (255, 255, 255))
        texto_geracao = fonte.render(f"GERAÇÃO: {geracao}", True, (255, 255, 255))
        texto_galinhas = fonte.render(f"GALINHAS SIMPLES INICIAIS: {qt_galinha}", True, (255, 255, 255))
        texto_galinhas_tofraco = fonte.render(f"GALINHAS TO FRACO INICIAIS: {qt_galinha_tofraco}", True, (255, 255, 255))

        # Desenha a grade do mapa no fundo
        desenhar_grade(tela)

        # Desenha a comida no mapa
        desenhar_comida(tela, comida_mapa, imagem_milho)

        # Desenha os textos na tela nas posições definidas
        tela.blit(texto_geracao, (10, 5))
        tela.blit(texto_turnos, (10, 35))
        tela.blit(texto_galinhas, (10, 65))
        tela.blit(texto_galinhas_tofraco, (10, 95))

        # Executa atualizações do jogo se não estiver pausado ou se for para avançar geração
        if not pause or avancar_geracao:
            turnos += 1  # Incrementa o contador de turnos

            # Calcula posições ocupadas para evitar colisões, com galinhas e pintinhos e obstáculos
            posicoes_ocupadas = {(g.x, g.y) for g in galinhas + pintinhos} | obstaculos

            # Atualiza cada ovo da lista de ovos simples
            for ovo in ovos[:]:
                ovo.atualizar()
                # Verifica se o ovo está pronto para eclodir e cria pintinho
                if ovo.pronto_para_eclodir():
                    pintinhos.append(Pintinho(ovo.x, ovo.y, imagem=imagem_pintinho))
                    ovos.remove(ovo)

            # Atualiza ovos da galinha "tofraco"
            for ovo in ovos_tofraco[:]:
                ovo.atualizar()
                if ovo.pronto_para_eclodir():
                    # Probabilidade para o ovo "tofraco" eclodir em pintinho "tofraco"
                    if random.random() < (probabilidade_nascer_ovo_tofraco / 100):
                        pintinhos_tofraco.append(PintinhoToFraco(ovo.x, ovo.y, imagem=imagem_pintinho_tofraco))
                    ovos_tofraco.remove(ovo)

            # Atualiza cada pintinho simples
            for pintinho in pintinhos[:]:
                # Pintinho age: busca comida, foge de raposa e movimenta
                pintinho.agir(comida_mapa, posicoes_ocupadas, raposas)
                posicoes_ocupadas.add((pintinho.x, pintinho.y))

                # Remove pintinho se morrer de fome
                if pintinho.fome <= 0:
                    pintinhos.remove(pintinho)
                # Se pronto para crescer, transforma em galinha
                elif pintinho.pronto_para_crescer():
                    galinhas.append(pintinho.transformar_em_galinha(imagem_galinha))
                    pintinhos.remove(pintinho)

            # Atualiza pintinhos "tofraco"
            for pintinho in pintinhos_tofraco[:]:
                pintinho.agir(comida_mapa, posicoes_ocupadas, raposas)
                posicoes_ocupadas.add((pintinho.x, pintinho.y))

                if pintinho.fome <= 0:
                    pintinhos_tofraco.remove(pintinho)
                elif pintinho.pronto_para_crescer():
                    galinhas_tofraco.append(pintinho.transformar_em_galinha(imagem_galinha_tofraco))
                    pintinhos_tofraco.remove(pintinho)

            # Atualiza galinhas simples
            for galinha in galinhas[:]:
                # Remove a posição antiga da galinha para atualizar o hitbox
                posicoes_ocupadas.discard((galinha.x, galinha.y))
                # Galinha age: foge, busca comida e se move
                galinha.agir(comida_mapa, posicoes_ocupadas, raposas)
                # Adiciona nova posição para colisões
                posicoes_ocupadas.add((galinha.x, galinha.y))

                # Remove galinha se morrer de fome
                if galinha.fome <= 0:
                    galinhas.remove(galinha)
                # Probabilidade para a galinha botar ovo
                elif random.random() < (probabilidade_ovo / 100):
                    galinha.botar_ovo(ovos, imagem_ovo)

            # Atualiza galinhas "tofraco"
            for galinha in galinhas_tofraco[:]:
                posicoes_ocupadas.discard((galinha.x, galinha.y))
                galinha.agir(comida_mapa, posicoes_ocupadas, raposas)
                posicoes_ocupadas.add((galinha.x, galinha.y))

                if galinha.fome <= 0:
                    galinhas_tofraco.remove(galinha)
                elif random.random() < (probabilidade_ovo_tofraco / 100):
                    galinha.botar_ovo(ovos_tofraco, imagem_ovo_tofraco)

            # Atualiza raposas
            posicoes_raposas = {(r.x, r.y) for r in raposas}  # posições atuais das raposas

            for raposa in raposas[:]:
                posicoes_raposas.discard((raposa.x, raposa.y))
                # Raposa age: caça galinhas ou se move aleatoriamente
                raposa.agir(galinhas, galinhas_tofraco, posicoes_raposas, obstaculos)
                posicoes_raposas.add((raposa.x, raposa.y))

                # Raposa morre de fome se o contador chegar a zero
                if raposa.fome <= 0:
                    raposas_eliminadas.append(raposa)
                    raposas.remove(raposa)
                else:
                    # Atualiza o fitness (tempo de vida) da raposa
                    raposa.fitness = turnos

            # Desenha ovos simples na tela
            for ovo in ovos:
                ovo.desenhar(tela, TAMANHO_CELULA)

            # Desenha ovos "tofraco"
            for ovo in ovos_tofraco:
                ovo.desenhar(tela, TAMANHO_CELULA)

            # Desenha pintinhos simples
            for pintinho in pintinhos:
                pintinho.desenhar(tela, TAMANHO_CELULA)

            # Desenha pintinhos "tofraco"
            for pintinho in pintinhos_tofraco:
                pintinho.desenhar(tela, TAMANHO_CELULA)

            # Desenha galinhas simples
            for galinha in galinhas:
                galinha.desenhar(tela, TAMANHO_CELULA)

            # Desenha galinhas "tofraco"
            for galinha in galinhas_tofraco:
                galinha.desenhar(tela, TAMANHO_CELULA)

            # Desenha raposas
            for raposa in raposas:
                raposa.desenhar(tela, TAMANHO_CELULA)

            # Incrementa o contador para geração periódica de comida
            contador_gerar_comida += 1
            if contador_gerar_comida >= INTERVALO_COMIDA:
                contador_gerar_comida = 0
                nova_comida = gerar_comida(quantidade_comida, obstaculos)
                # Atualiza a comida no mapa
                comida_mapa.update(nova_comida)

            # Verifica se deve avançar para próxima geração ou se não há raposas vivas
            if avancar_geracao or raposas == []:
                mostrando_ranking = True
                # Junta raposas eliminadas e vivas para o ranking
                raposas_para_ranking = raposas_eliminadas + raposas
                avancar_geracao = False
        elif pause:
            for ovo in ovos: ovo.desenhar(tela, TAMANHO_CELULA)
            for ovo in ovos_tofraco: ovo.desenhar(tela, TAMANHO_CELULA)
            for pintinho in pintinhos: pintinho.desenhar(tela, TAMANHO_CELULA)
            for pintinho in pintinhos_tofraco: pintinho.desenhar(tela, TAMANHO_CELULA)
            for galinha in galinhas: galinha.desenhar(tela, TAMANHO_CELULA)
            for galinha in galinhas_tofraco: galinha.desenhar(tela, TAMANHO_CELULA)
            for raposa in raposas: raposa.desenhar(tela, TAMANHO_CELULA)
        # Atualiza o display e controla o FPS
        pygame.display.flip()
        relogio.tick(FPS)

    # Encerra o pygame ao sair do loop principal
    pygame.quit()

# Executa a função main apenas se este arquivo for executado diretamente
if __name__ == '__main__':
    main()
