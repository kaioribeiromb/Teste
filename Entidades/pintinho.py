from .entidade import Entidade
from .galinha import Galinha

class Pintinho(Galinha):
    """
    Representa um pintinho, que herda de Galinha e indiretamente de Entidade,
    com características específicas:
    - Move-se e come milho como a galinha.
    - Tem medo de raposas e foge delas quando estão próximas, mesmo não sendo presa.
    - Seu objetivo é comer para não morrer e alcançar maturidade para virar galinha.
    """

    def __init__(self, x, y, imagem=None):
        """
        Inicializa o pintinho com:
        - Posição (x, y).
        - Fome inicial, máxima e recuperação ao comer milho.
        - Tempo necessário para amadurecer e virar galinha adulta.
        """
        super().__init__(x, y, imagem)
        self.fome = 20
        self.fome_maxima = 30
        self.recupera_fome = 3
        self.tempo_para_virar_galinha = 20

    def agir(self, comida_mapa, posicoes_ocupadas, raposas):
        """
        Comportamento do pintinho, baseado na galinha:
        - Corre atrás do milho mais próximo.
        - Foge da raposa se esta estiver ao alcance visual.
        - Não se move na diagonal.
        - A cada ação, diminui o tempo para virar galinha adulta (amadurece).
        """
        self.tempo_para_virar_galinha -= 1
        super().agir(comida_mapa, posicoes_ocupadas, raposas)

    def pronto_para_crescer(self):
        """
        Verifica se o pintinho já está pronto para se transformar em galinha,
        retornando True se o tempo de maturação chegou a zero ou menos.
        """
        return self.tempo_para_virar_galinha <= 0

    def transformar_em_galinha(self, imagem_galinha):
        """
        Realiza a transformação do pintinho em galinha adulta:
        - Cria uma nova instância Galinha na mesma posição com a imagem fornecida.
        - Mantém o nível atual de fome do pintinho na nova galinha.
        """
        galinha = Galinha(self.x, self.y, imagem_galinha)
        galinha.fome = self.fome
        return galinha
