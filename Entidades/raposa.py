from .entidade import Entidade
from config import VERMELHO, LARGURA_TELA, ALTURA_TELA, TAMANHO_CELULA
import pygame
import random
import numpy as np
from sklearn.cluster import KMeans

class Raposa(Entidade):
    """
    Representa uma raposa no jogo, filha da classe Entidade, com atributos e comportamentos
    específicos para caçar galinhas, se mover no cenário, descansar e agir conforme sua fome.

    A raposa possui genes que influenciam seu comportamento de caça e movimentação,
    pode dormir após comer e seu objetivo é maximizar a quantidade de galinhas comidas
    sem morrer de fome.
    """

    def __init__(self, x, y, imagem):
        """
        Inicializa a raposa com:
        - Posição inicial (x, y)
        - Imagem para renderização e imagem original para virar horizontalmente
        - Fome atual e máxima, além de recuperação de fome ao comer
        - Contador de rodadas dormindo
        - Genes que influenciam, como: risco de competição, persistência no alvo, peso do cluster e impulsividade
        - Estado inicial de fitness, persistência e alvo de cluster
        """
        super().__init__(x, y, VERMELHO)
        self.fome = 50
        self.fome_maxima = 80
        self.recupera_fome = 30
        self.imagem = imagem
        self.imagem_original = imagem
        self.dormindo = 0  # contador de rodadas de sono
        self.genes = [
            random.uniform(0.0, 1.0),  # risco_competicao
            random.randint(1, 50),     # persistencia_alvo
            random.uniform(0.0, 1.0),  # peso_cluster
            random.uniform(0.0, 1.0)   # impulsividade
        ]
        self.fitness = 0
        self.rounds_persistindo = 0
        self.alvo_cluster_atual = None

    def desenhar(self, tela, TAMANHO_CELULA):
        """
        Desenha a raposa na tela usando sua imagem atual na posição calculada
        pelo tamanho da célula multiplicado pelas coordenadas (x, y).
        """
        if self.imagem:
            tela.blit(self.imagem, (self.x * TAMANHO_CELULA, self.y * TAMANHO_CELULA))
        else:
            super().desenhar(tela, TAMANHO_CELULA)

    def mover(self, dx, dy, max_x, max_y):
        """
        Move a raposa dentro dos limites do cenário.

        Ajusta a imagem para "olhar" para a direita (imagem original) se
        o movimento for para dx > 0, ou espelha horizontalmente se dx < 0.

        Garante que as coordenadas x e y permaneçam dentro do intervalo permitido.
        """
        if dx > 0:
            self.direcao = 1
            self.imagem = self.imagem_original
        elif dx < 0:
            self.direcao = -1
            self.imagem = pygame.transform.flip(self.imagem_original, True, False)

        self.x = max(0, min(self.x + dx, max_x - 1))
        self.y = max(0, min(self.y + dy, max_y - 1))

    def agir(self, galinhas, galinhas_tofraco, posicoes_raposas, obstaculos,
             rodadas_sono=2, n_clusters=3, tam_min_cluster=2):
        """
        Controla o comportamento da raposa a cada rodada:

        - Se estiver dormindo, decrementa o contador e não age.
        - Diminui a fome a cada rodada.
        - Se houver galinhas (normais e tofraco), realiza clustering com KMeans para identificar
          grupos a serem perseguidos, utilizando genes para ponderar risco de competição,
          persistência no alvo e peso do cluster.
        - Escolhe o melhor cluster para perseguir, seleciona a galinha mais próxima dentro dele,
          e tenta se mover em direção a essa galinha nas quatro direções cardeais.
        - Ao alcançar a galinha, calcula a probabilidade de ataque baseada no gene de impulsividade
          e fome atual; se atacar, come a galinha, recupera fome e entra em sono.
        - Se decidir não atacar, tenta recuar para não bloquear a presa; caso não consiga, tenta
          movimento aleatório.
        - Se não houver galinhas, move-se aleatoriamente tentando evitar obstáculos e outras raposas.
        """
        # Dormir se necessário
        if self.dormindo > 0:
            self.dormindo -= 1
            return

        # Diminui a fome por rodada
        self.fome -= 1

        ocupados = set(posicoes_raposas) | set(obstaculos)

        if len(galinhas + galinhas_tofraco):
            coords = [(g.x, g.y) for g in galinhas + galinhas_tofraco]
            k = min(n_clusters, len(galinhas + galinhas_tofraco))  # Clusters limitados pelo número de galinhas

            kmeans = KMeans(n_clusters=k, n_init=10)
            kmeans.fit(coords)

            rap_pos = np.array([self.x, self.y])
            melhor_score = -float('inf')
            melhor_cluster = None

            raposas_coords = np.array([(r[0], r[1]) for r in posicoes_raposas])
            raposas_labels = kmeans.predict(raposas_coords) if len(raposas_coords) > 0 else []

            for cluster_idx in range(k):
                indices_cluster = np.where(kmeans.labels_ == cluster_idx)[0]
                centroide = kmeans.cluster_centers_[cluster_idx]
                dist = float(np.linalg.norm(centroide - rap_pos))
                num_raposas_no_cluster = sum(1 for i, r_label in enumerate(raposas_labels) if r_label == cluster_idx)

                score = (self.genes[2] * len(indices_cluster)) - ((1 - self.genes[0]) * num_raposas_no_cluster) - (0.2 * dist)

                if self.alvo_cluster_atual == cluster_idx and self.rounds_persistindo < self.genes[1]:
                    score += 10

                if score > melhor_score:
                    melhor_score = score
                    melhor_cluster = cluster_idx
                    melhor_centroid = centroide
                    melhor_dist = dist

            if melhor_cluster is not None:
                if self.alvo_cluster_atual == melhor_cluster:
                    self.rounds_persistindo += 1
                else:
                    self.alvo_cluster_atual = melhor_cluster
                    self.rounds_persistindo = 1

                indices_cluster = np.where(kmeans.labels_ == melhor_cluster)[0]
                galinhas_totais = galinhas + galinhas_tofraco
                galinhas_no_cluster = [galinhas_totais[i] for i in indices_cluster]
                galinha_alvo = min(galinhas_no_cluster, key=lambda g: abs(g.x - self.x) + abs(g.y - self.y))

                dx = dy = 0
                if galinha_alvo.x > self.x:
                    dx = 1
                elif galinha_alvo.x < self.x:
                    dx = -1
                if galinha_alvo.y > self.y:
                    dy = 1
                elif galinha_alvo.y < self.y:
                    dy = -1

                novo_x = self.x + dx
                novo_y = self.y + dy

                if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                    0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                    (novo_x, novo_y) not in ocupados):

                    self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)

                if self.x == galinha_alvo.x and self.y == galinha_alvo.y:
                    fome_relativa = 1 - (self.fome / self.fome_maxima)
                    peso_fome = 0.8
                    prob_ataque = min(1.0, self.genes[3] + fome_relativa * peso_fome)

                    if random.random() < prob_ataque:
                        if galinha_alvo in galinhas:
                            galinhas.remove(galinha_alvo)
                        else:
                            galinhas_tofraco.remove(galinha_alvo)
                        self.fome = min(self.fome + self.recupera_fome, self.fome_maxima)
                        self.dormindo = rodadas_sono
                        self.alvo_cluster_atual = None
                        self.rounds_persistindo = 0
                else:
                    moved_back = False
                    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                    direcoes.sort(key=lambda d: abs((self.x + d[0]) - galinha_alvo.x) + abs((self.y + d[1]) - galinha_alvo.y), reverse=True)
                    for dx, dy in direcoes:
                        novo_x = self.x + dx
                        novo_y = self.y + dy
                        if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                            0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                            (novo_x, novo_y) not in ocupados):
                            self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                            moved_back = True
                            break
                    if not moved_back:
                        for dx, dy in random.sample(direcoes, len(direcoes)):
                            novo_x = self.x + dx
                            novo_y = self.y + dy
                            if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                                0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                                (novo_x, novo_y) not in ocupados):
                                self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                                moved_back = True
                                break
                    self.alvo_cluster_atual = None
                    self.rounds_persistindo = 0
            else:
                direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                random.shuffle(direcoes)
                for dx, dy in direcoes:
                    novo_x = self.x + dx
                    novo_y = self.y + dy
                    if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                        0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                        (novo_x, novo_y) not in ocupados):
                        self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                        break
        else:
            direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            random.shuffle(direcoes)
            for dx, dy in direcoes:
                novo_x = self.x + dx
                novo_y = self.y + dy
                if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                    0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                    (novo_x, novo_y) not in ocupados):
                    self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                    break
