import os
import pygame
from config import *

# ---------| IMAGENS |---------

# Obtém o diretório onde está este arquivo Python
diretorio_atual = os.path.dirname(os.path.abspath(__file__))

# Define o caminho da pasta de imagens relativa ao diretório atual
caminho_da_pasta = os.path.join(diretorio_atual, "Images")

# Carrega e redimensiona a imagem da galinha
imagem_galinha = pygame.image.load(os.path.join(caminho_da_pasta, "galinha.png"))
imagem_galinha = pygame.transform.scale(imagem_galinha, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem da galinha tofraco
imagem_galinha_tofraco = pygame.image.load(os.path.join(caminho_da_pasta, "galinha_tofraco.png"))
imagem_galinha_tofraco = pygame.transform.scale(imagem_galinha_tofraco, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem da raposa
imagem_raposa = pygame.image.load(os.path.join(caminho_da_pasta, "raposa.png"))
imagem_raposa = pygame.transform.scale(imagem_raposa, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem do milho
imagem_milho = pygame.image.load(os.path.join(caminho_da_pasta, "milho.png"))
imagem_milho = pygame.transform.scale(imagem_milho, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem de fundo, ajustando ao tamanho da tela
imagem_fundo = pygame.image.load(os.path.join(caminho_da_pasta, "Campo.png"))
imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA_TELA, ALTURA_TELA))

# Carrega e redimensiona a imagem do ovo
imagem_ovo = pygame.image.load(os.path.join(caminho_da_pasta, "ovo.png"))
imagem_ovo = pygame.transform.scale(imagem_ovo, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem do ovo tofraco
imagem_ovo_tofraco = pygame.image.load(os.path.join(caminho_da_pasta, "ovo_tofraco.png"))
imagem_ovo_tofraco = pygame.transform.scale(imagem_ovo_tofraco, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem do pintinho
imagem_pintinho = pygame.image.load(os.path.join(caminho_da_pasta, "pintinho.png"))
imagem_pintinho = pygame.transform.scale(imagem_pintinho, (TAMANHO_CELULA, TAMANHO_CELULA))

# Carrega e redimensiona a imagem do pintinho tofraco
imagem_pintinho_tofraco = pygame.image.load(os.path.join(caminho_da_pasta, "pintinho_tofraco.png"))
imagem_pintinho_tofraco = pygame.transform.scale(imagem_pintinho_tofraco, (TAMANHO_CELULA, TAMANHO_CELULA))
