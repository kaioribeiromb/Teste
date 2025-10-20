from .galinha import Galinha
from .ovo import Ovo

class GalinhaTofraco(Galinha):
    """
    Representa uma variação da Galinha chamada 'tofraco'.

    Comportamento:
    - Igual à Galinha padrão em todos os aspectos.
    - Contudo, só se agrupa com outras GalinhaTofraco, ignorando galinhas de outros tipos.
    """

    def __init__(self, x, y, imagem=None):
        """
        Inicializa a GalinhaTofraco na posição dada, com imagem opcional.

        Pode ser customizado para alterar atributos como cor, se necessário.
        """
        super().__init__(x, y, imagem)
        # Aqui pode-se alterar atributos específicos da subclasse, ex: cor

    def agir(self, comida_mapa, posicoes_ocupadas, raposas, outras_galinhas=None, distancia_fuga=3):
        """
        Controla o comportamento da galinha tofraco.

        Filtra a lista de outras galinhas para incluir apenas instâncias da mesma classe (GalinhaTofraco)
        para o comportamento de agrupamento, mantendo o restante do funcionamento da classe pai.

        Parâmetros:
        - comida_mapa: posições de milho no mapa.
        - posicoes_ocupadas: posições ocupadas no mapa.
        - raposas: lista de raposas próximas.
        - outras_galinhas: lista geral de galinhas para possível agrupamento.
        - distancia_fuga: distância para detecção de raposas.
        """
        if outras_galinhas:
            apenas_tofraco = [g for g in outras_galinhas if isinstance(g, GalinhaTofraco)]
        else:
            apenas_tofraco = None

        # Delegar ação para o método da classe base, passando a lista filtrada
        return super().agir(comida_mapa, posicoes_ocupadas, raposas, outras_galinhas=apenas_tofraco, distancia_fuga=distancia_fuga)
    
    def botar_ovo(self, lista_ovos, imagem_ovo):
        """
        Gera um ovo na posição atual da galinha tofraco e adiciona à lista de ovos.

        Parâmetros:
        - lista_ovos: lista onde o ovo será inserido.
        - imagem_ovo: imagem do ovo para ser usada.
        """
        ovo = Ovo(self.x, self.y, imagem=imagem_ovo)
        lista_ovos.append(ovo)
