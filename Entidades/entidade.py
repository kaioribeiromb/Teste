import pygame

class Entidade:
    """
    Interface base para todas as entidades do programa.

    Define os atributos e métodos essenciais que outras classes herdarão
    e irão sobrescrever conforme a necessidade específica de cada entidade.
    """

    def __init__(self, x, y, cor):
        """
        Inicializa a entidade com posição.

        Parâmetros:
        - x (int): posição horizontal na grade.
        - y (int): posição vertical na grade.
        """
        self.x = x
        self.y = y
        self.cor = cor

    def desenhar(self, tela, TAMANHO_CELULA):
        """
        Desenha a entidade na tela.

        Classe que será sobescrita

        Parâmetros:
        - tela (pygame.Surface): superfície onde a entidade será desenhada.
        - TAMANHO_CELULA (int): tamanho em pixels de cada célula do grid.
        """
        pygame.draw.rect(tela, self.cor, (
            self.x * TAMANHO_CELULA,
            self.y * TAMANHO_CELULA,
            TAMANHO_CELULA,
            TAMANHO_CELULA
        ))

    def mover(self, dx, dy, max_x, max_y):
        """
        Move a entidade dentro dos limites especificados.

        Atualiza a posição da entidade com o deslocamento dx e dy,
        garantindo que ela não ultrapasse as bordas do cenário (0 até max-1).

        Parâmetros:
        - dx (int): deslocamento horizontal (positivo ou negativo).
        - dy (int): deslocamento vertical (positivo ou negativo).
        - max_x (int): limite máximo no eixo x (largura do grid).
        - max_y (int): limite máximo no eixo y (altura do grid).
        """
        self.x = max(0, min(self.x + dx, max_x - 1))
        self.y = max(0, min(self.y + dy, max_y - 1))
