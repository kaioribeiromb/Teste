from .entidade import Entidade
from .galinha_tofraco import GalinhaTofraco

class PintinhoToFraco(GalinhaTofraco):
    """
    Representa um pintinho 'tofraco', uma versão mais fraca e medrosa do pintinho comum,
    herdando de GalinhaTofraco, que por sua vez é filha da Galinha.
    
    Características específicas:
    - Menor energia e fome máxima em comparação ao pintinho comum.
    - Recuperação de fome menor ao comer milho.
    - Tempo de maturação maior para virar galinha adulta.
    - Medo da raposa com alcance maior.
    """

    def __init__(self, x, y, imagem=None):
        """
        Inicializa o pintinho tofraco com:
        - Posição (x, y).
        - Fome inicial e máxima reduzidas.
        - Quantidade de fome recuperada ao comer.
        - Tempo para amadurecer maior.
        - Alcance maior para detecção de raposas (medo).
        """
        super().__init__(x, y, imagem)
        self.fome = 15
        self.fome_maxima = 20
        self.recupera_fome = 3
        self.tempo_para_virar_galinha = 30
        self.alcance_medo = 6  # Alcance maior que o do pintinho comum

    def agir(self, comida_mapa, posicoes_ocupadas, raposas):
        """
        Comportamento similar ao pintinho comum, porém:
        - Foge de raposas a uma distância maior (usando alcance_medo).
        - Diminui o tempo para virar galinha a cada ação.
        """
        self.tempo_para_virar_galinha -= 1
        super().agir(comida_mapa, posicoes_ocupadas, raposas)

    def pronto_para_crescer(self):
        """
        Verifica se já pode se transformar em galinha adulta.
        """
        return self.tempo_para_virar_galinha <= 0

    def transformar_em_galinha(self, imagem_galinha):
        """
        Realiza a transformação do pintinho tofraco em galinha adulta do tipo GalinhaTofraco,
        mantendo o nível atual de fome.
        """
        galinha = GalinhaTofraco(self.x, self.y, imagem_galinha)
        galinha.fome = self.fome
        return galinha
