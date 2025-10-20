import random

# ---------------------| Informações base principais do game |---------------------

# Velocidade do game (frames por segundo)
FPS = 5

# Dimensões da tela do jogo
LARGURA_TELA = 1500
ALTURA_TELA = 800

# Tamanho das células do grid (não mexer para manter a integridade das hitboxes)
TAMANHO_CELULA = 35

# Quantidades iniciais das entidades no jogo, geradas aleatoriamente dentro de um intervalo
qt_galinhas = random.randint(1, 35)           # Quantidade inicial de galinhas padrão
qt_galinhas_tofraco = random.randint(1, 35)   # Quantidade inicial de galinhas tofraco
# qt_galinhas = 1                             # Exemplo para fixar quantidade manualmente
# qt_galinhas_tofraco = 1                     # Exemplo para fixar quantidade manualmente
qt_raposas = 6                                # Quantidade inicial de raposas
qt_comida_inicial = 40                        # Quantidade inicial de comida no mapa

# Configurações para geração de comida durante o jogo
INTERVALO_COMIDA = 5         # Intervalo em rodadas para gerar nova comida
quantidade_comida = 30       # Quantidade de comida gerada a cada intervalo

# Probabilidades relacionadas a ovos
probabilidade_ovo = 4                 # Probabilidade padrão de uma galinha botar ovo
probabilidade_ovo_tofraco = 8         # Probabilidade para galinha tofraco botar ovo
probabilidade_nascer_ovo_tofraco = 50  # Probabilidade do ovo tofraco eclodir

# Cores RGB usadas no jogo
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (200, 0, 0)
AMARELO = (255, 255, 0)
VERDE = (0, 200, 0)
CINZA = (50, 50, 50)
