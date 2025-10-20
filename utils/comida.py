from config import VERDE, TAMANHO_CELULA
import pygame


def desenhar_comida(tela, comida_mapa, imagem_milho):
    for pos in comida_mapa:
        tela.blit(imagem_milho, (pos[0] * TAMANHO_CELULA, pos[1] * TAMANHO_CELULA))

