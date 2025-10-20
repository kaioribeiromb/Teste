from .entidade import Entidade
from config import AMARELO, LARGURA_TELA, ALTURA_TELA, TAMANHO_CELULA
from .ovo import Ovo
import random
import pygame

class Galinha(Entidade):
    """
    Representa a galinha no jogo, herdando da entidade base.

    Comportamento:
    - Move-se para buscar milho no mapa.
    - Foge da raposa ao detectá-la dentro do campo de visão.
    - Pode botar ovos aleatoriamente, que futuramente viram pintinhos.
    - Evita movimentos diagonais, movimentando-se apenas nas 4 direções cardeais.
    """

    def __init__(self, x, y, imagem=None):
        """
        Inicializa a galinha com sua posição, fome e imagem opcional.

        Atributos relacionados à fome:
        - fome: nível atual de fome da galinha.
        - fome_maxima: máximo que a fome pode atingir.
        - recupera_fome: quantidade recuperada ao comer milho.
        """
        super().__init__(x, y, AMARELO)
        self.fome = 30
        self.fome_maxima = 40
        self.recupera_fome = 5
        self.imagem = imagem

    def desenhar(self, tela, TAMANHO_CELULA):
        """
        Desenha a galinha na tela na posição atual.

        Usa a imagem da galinha se disponível; caso contrário,
        usa o método padrão da classe base para desenhar um retângulo.
        """
        if self.imagem:
            tela.blit(self.imagem, (self.x * TAMANHO_CELULA, self.y * TAMANHO_CELULA))
        else:
            super().desenhar(tela, TAMANHO_CELULA)

    def agir(self, comida_mapa, posicoes_ocupadas, raposas, outras_galinhas=None, distancia_fuga=3):
        """
        Controla o comportamento da galinha a cada rodada.

        Comportamentos:
        - Diminui a fome a cada rodada.
        - Detecta a raposa mais próxima dentro de um raio de fuga e foge dela.
        - Se não estiver fugindo, tenta se mover para milho próximo ou se agrupar com outras galinhas.
        - Se não conseguir se mover para um alvo específico, move-se aleatoriamente.
        - Come milho ao alcançar uma posição com comida, recuperando fome.

        Parâmetros:
        - comida_mapa (list of tuples): posições onde há milho no mapa.
        - posicoes_ocupadas (set): posições que não podem ser ocupadas pela galinha.
        - raposas (list): lista de objetos raposa para detectar perigo.
        - outras_galinhas (list, opcional): outras galinhas para comportamento de agrupamento.
        - distancia_fuga (int): raio máximo para que a galinha detecte raposas e fuja.
        """
        self.fome -= 1

        # Detecta a raposa mais próxima e a distância até ela
        raposa_perto = None
        menor_distancia = float('inf')
        for r in raposas:
            dist = abs(r.x - self.x) + abs(r.y - self.y)
            if dist < menor_distancia:
                menor_distancia = dist
                raposa_perto = r

        # Se raposa está próxima o suficiente, foge dela
        if raposa_perto and menor_distancia <= distancia_fuga:
            direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            melhor_direcao = None
            maior_dist = -1

            for dx, dy in direcoes:
                novo_x = self.x + dx
                novo_y = self.y + dy

                # Verifica se o movimento é possível e qual direção aumenta a distância da raposa
                if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                    0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                    (novo_x, novo_y) not in posicoes_ocupadas):

                    dist = abs(novo_x - raposa_perto.x) + abs(novo_y - raposa_perto.y)
                    if dist > maior_dist:
                        maior_dist = dist
                        melhor_direcao = (dx, dy)

            if melhor_direcao:
                self.mover(melhor_direcao[0], melhor_direcao[1],
                           LARGURA_TELA // TAMANHO_CELULA,
                           ALTURA_TELA // TAMANHO_CELULA)
            else:
                # Se não conseguir fugir, tenta movimento aleatório
                self.mover_aleatorio_livre(posicoes_ocupadas)
            return  # termina ação após fugir

        # Caso não esteja fugindo, combina busca por comida e agrupamento

        # Parâmetros para agrupamento
        forca_agrupamento = 60   # intensidade de priorização do agrupamento (0 a 100)
        raio_agrupamento = 6     # raio em Manhattan para considerar galinhas vizinhas
        influencia = forca_agrupamento / 100.0

        target_x = None
        target_y = None

        # Encontrar o milho mais próximo
        comida_mais_proxima = None
        if comida_mapa:
            comida_mais_proxima = min(comida_mapa, key=lambda pos: abs(pos[0] - self.x) + abs(pos[1] - self.y))

        # Calcular o centro das galinhas vizinhas para agrupamento
        alvo_agrup = None
        if outras_galinhas:
            vizinhas = [g for g in outras_galinhas if g is not self and abs(g.x - self.x) + abs(g.y - self.y) <= raio_agrupamento]
            if vizinhas:
                avg_x = sum(g.x for g in vizinhas) / len(vizinhas)
                avg_y = sum(g.y for g in vizinhas) / len(vizinhas)
                alvo_agrup = (avg_x, avg_y)

        # Decide o alvo combinando comida e agrupamento, ponderando pela influência
        if alvo_agrup and random.random() < influencia:
            if comida_mais_proxima:
                peso_group = influencia
                peso_food = 1 - peso_group
                target_x = round(peso_food * comida_mais_proxima[0] + peso_group * alvo_agrup[0])
                target_y = round(peso_food * comida_mais_proxima[1] + peso_group * alvo_agrup[1])
            else:
                target_x = round(alvo_agrup[0])
                target_y = round(alvo_agrup[1])
        elif comida_mais_proxima:
            target_x, target_y = comida_mais_proxima

        # Função auxiliar para tentar mover na direção do alvo
        def tentar_mover_para(tx, ty):
            if tx is None:
                return False
            direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            ord_d = sorted(direcoes, key=lambda d: (abs((self.x + d[0]) - tx) + abs((self.y + d[1]) - ty)))
            for dx, dy in ord_d:
                nx, ny = self.x + dx, self.y + dy
                if (0 <= nx < LARGURA_TELA // TAMANHO_CELULA and
                    0 <= ny < ALTURA_TELA // TAMANHO_CELULA and
                    (nx, ny) not in posicoes_ocupadas):
                    self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                    return True
            return False

        # Tenta mover para o alvo calculado, se não conseguir, move aleatoriamente
        moved = tentar_mover_para(target_x, target_y)
        if not moved:
            self.mover_aleatorio_livre(posicoes_ocupadas)

        # Se encontrou milho, come e recupera fome
        if (self.x, self.y) in comida_mapa:
            self.fome = min(self.fome + self.recupera_fome, self.fome_maxima)
            comida_mapa.remove((self.x, self.y))

    def mover_aleatorio_livre(self, posicoes_ocupadas):
        """
        Move a galinha aleatoriamente para uma posição livre adjacente.

        Usa movimentação apenas nas 4 direções cardeais e garante não sair do mapa
        ou ocupar posições bloqueadas.
        """
        direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        random.shuffle(direcoes)

        for dx, dy in direcoes:
            novo_x = self.x + dx
            novo_y = self.y + dy
            if (0 <= novo_x < LARGURA_TELA // TAMANHO_CELULA and
                0 <= novo_y < ALTURA_TELA // TAMANHO_CELULA and
                (novo_x, novo_y) not in posicoes_ocupadas):
                self.mover(dx, dy, LARGURA_TELA // TAMANHO_CELULA, ALTURA_TELA // TAMANHO_CELULA)
                break

    def botar_ovo(self, ovos, imagem_ovo=None):
        """
        Cria um ovo na posição atual da galinha e adiciona à lista de ovos.

        O ovo poderá futuramente evoluir para pintinho e depois galinha.

        Parâmetros:
        - ovos (list): lista onde o ovo será adicionado.
        - imagem_ovo (opcional): imagem para o ovo.
        """
        ovos.append(Ovo(self.x, self.y, imagem=imagem_ovo))
