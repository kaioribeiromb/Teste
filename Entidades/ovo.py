import pygame

class Ovo:
    """
    Representa um ovo no mapa, que não herda da classe Entidade.

    Funcionalidade:
    - O ovo é colocado em uma posição no mapa (geralmente pela galinha).
    - Após um tempo determinado (tempo_eclosao), o ovo se transforma em pintinho.
    """

    def __init__(self, x, y, tempo_eclosao=10, imagem=None):
        """
        Inicializa o ovo com:
        - Posição (x, y) no mapa.
        - Tempo até a eclosão (quantidade de ciclos até virar pintinho).
        - Imagem para desenhar o ovo (opcional).
        """
        self.x = x
        self.y = y
        self.tempo_eclosao = tempo_eclosao
        self.imagem = imagem

    def atualizar(self):
        """
        Decrementa o tempo de eclosão do ovo a cada ciclo/rodada.
        Quando chega a zero, o ovo está pronto para virar pintinho.
        """
        self.tempo_eclosao -= 1

    def pronto_para_eclodir(self):
        """
        Retorna True se o tempo de eclosão acabou (tempo_eclosao <= 0),
        indicando que o ovo deve virar pintinho.
        """
        return self.tempo_eclosao <= 0

    def desenhar(self, tela, TAMANHO_CELULA):
        """
        Desenha o ovo na tela no local correspondente, usando:
        - A imagem do ovo, se disponível;
        - Caso contrário, um círculo branco como representação padrão.
        """
        if self.imagem:
            tela.blit(self.imagem, (self.x * TAMANHO_CELULA, self.y * TAMANHO_CELULA))
        else:
            pygame.draw.circle(tela, (255, 255, 255),  # cor branca
                               (self.x * TAMANHO_CELULA + TAMANHO_CELULA // 2,
                                self.y * TAMANHO_CELULA + TAMANHO_CELULA // 2),
                               TAMANHO_CELULA // 3)
