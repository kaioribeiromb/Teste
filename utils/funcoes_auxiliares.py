import random
from Entidades.galinha import Galinha
from Entidades.galinha_tofraco import GalinhaTofraco
from Entidades.raposa import Raposa
from config import LARGURA_TELA, ALTURA_TELA, TAMANHO_CELULA, CINZA
import pygame

def crossover(genes_pai1, genes_pai2):
    """
    Realiza o crossover simples entre dois conjuntos de genes.
    Para cada gene, escolhe aleatoriamente o gene do pai1 ou do pai2.

    Args:
        genes_pai1 (list): Lista de genes do pai 1.
        genes_pai2 (list): Lista de genes do pai 2.

    Returns:
        list: Nova lista de genes resultante do crossover.
    """
    genes_filho = []
    for g1, g2 in zip(genes_pai1, genes_pai2):
        genes_filho.append(g1 if random.random() < 0.5 else g2)
    return genes_filho

def mutacao(genes, taxa_mutacao=0.1, magnitude=0.2):
    """
    Aplica mutação nos genes com uma certa taxa de mutação.
    Cada gene tem uma chance de ser alterado levemente dentro da magnitude especificada.

    Args:
        genes (list): Lista original de genes.
        taxa_mutacao (float): Probabilidade de mutação por gene (default 0.1).
        magnitude (float): Magnitude relativa da mutação (default 0.2).

    Returns:
        list: Lista de genes após possível mutação.
    """
    genes_mutados = []
    for g in genes:
        if random.random() < taxa_mutacao:
            # Para o gene na posição 1 (índice 1), trata-se como inteiro e limita valores
            if g == genes[1]:
                delta = (int)(g * magnitude * (random.random()*2 - 1))
                if (g + delta) > 10:
                    g_novo = 10
                else:
                    g_novo = max(0, g + delta)  # garante que o valor não seja negativo
            else:
                delta = g * magnitude * (random.random()*2 - 1)
                if (g + delta) > 1.0:
                    g_novo = 1.0
                else:
                    g_novo = max(0, g + delta)  # garante que o valor não seja negativo
            genes_mutados.append(g_novo)
        else:
            genes_mutados.append(g)
    return genes_mutados

def desenhar_grade(tela):
    """
    Desenha uma grade na tela usando linhas verticais e horizontais.

    Args:
        tela (pygame.Surface): Superfície do pygame onde a grade será desenhada.
    """
    for x in range(0, LARGURA_TELA, TAMANHO_CELULA):
        pygame.draw.line(tela, CINZA, (x, 0), (x, ALTURA_TELA))
    for y in range(0, ALTURA_TELA, TAMANHO_CELULA):
        pygame.draw.line(tela, CINZA, (0, y), (LARGURA_TELA, y))

def criar_galinhas(n, imagem_galinha=None, obstaculos=set()):
    """
    Cria uma lista de instâncias de Galinha posicionadas aleatoriamente,
    evitando posições ocupadas por obstáculos.

    Args:
        n (int): Número de galinhas a criar.
        imagem_galinha (pygame.Surface or None): Imagem opcional para as galinhas.
        obstaculos (set of tuples): Conjunto de posições (x, y) que não podem ser usadas.

    Returns:
        list: Lista de objetos Galinha criados.
    """
    galinhas = []
    while len(galinhas) < n:
        x = random.randint(0, LARGURA_TELA // TAMANHO_CELULA - 1)
        y = random.randint(0, ALTURA_TELA // TAMANHO_CELULA - 1)
        if (x, y) not in obstaculos:
            galinhas.append(Galinha(x, y, imagem=imagem_galinha))
    return galinhas

def criar_galinha_tofraco(n, imagem_galinha_tofraco=None, obstaculos=set()):
    """
    Cria uma lista de instâncias de GalinhaTofraco posicionadas aleatoriamente,
    evitando posições ocupadas por obstáculos.

    Args:
        n (int): Número de galinhas tofraco a criar.
        imagem_galinha_tofraco (pygame.Surface or None): Imagem opcional para as galinhas tofraco.
        obstaculos (set of tuples): Conjunto de posições (x, y) que não podem ser usadas.

    Returns:
        list: Lista de objetos GalinhaTofraco criados.
    """
    galinhas_tofraco = []
    while len(galinhas_tofraco) < n:
        x = random.randint(0, LARGURA_TELA // TAMANHO_CELULA - 1)
        y = random.randint(0, ALTURA_TELA // TAMANHO_CELULA - 1)
        if (x, y) not in obstaculos:
            galinhas_tofraco.append(GalinhaTofraco(x, y, imagem=imagem_galinha_tofraco))
    return galinhas_tofraco

def criar_raposas(n, imagem_raposa=None, obstaculos=set()):
    """
    Cria uma lista de instâncias de Raposa posicionadas aleatoriamente,
    evitando posições ocupadas por obstáculos.

    Args:
        n (int): Número de raposas a criar.
        imagem_raposa (pygame.Surface or None): Imagem opcional para as raposas.
        obstaculos (set of tuples): Conjunto de posições (x, y) que não podem ser usadas.

    Returns:
        list: Lista de objetos Raposa criados.
    """
    raposas = []
    while len(raposas) < n:
        x = random.randint(0, LARGURA_TELA // TAMANHO_CELULA - 1)
        y = random.randint(0, ALTURA_TELA // TAMANHO_CELULA - 1)
        if (x, y) not in obstaculos:
            raposas.append(Raposa(x, y, imagem=imagem_raposa))
    return raposas

def nova_geracao(n, imagem_raposa=None, obstaculos=set(), raposas_ordenadas=[]):
    """
    Cria uma nova geração de raposas a partir de uma lista ordenada de raposas (pais).
    Aplica seleção, crossover e mutação para gerar novos indivíduos.

    Args:
        n (int): Número de raposas a criar na nova geração.
        imagem_raposa (pygame.Surface or None): Imagem para as raposas.
        obstaculos (set of tuples): Conjunto de posições que não podem ser usadas.
        raposas_ordenadas (list): Lista de raposas ordenadas (melhores pais) para reprodução.

    Returns:
        list: Lista de novas raposas criadas.
    """
    raposas = []
    while len(raposas) < n:
        # Seleção simples: escolhe os dois melhores pais
        if len(raposas_ordenadas) < 2:
            pai1 = raposas_ordenadas[0]
            pai2 = raposas_ordenadas[1]
        else: 
            pai1 = pai2 = raposas_ordenadas[0]
            
        # Crossover dos genes dos pais
        genes_filho = crossover(pai1.genes, pai2.genes)
        pior_r = raposas_ordenadas[1]

        # Calcula taxa de mutação adaptativa baseada no fitness do pior pai
        taxa_mutacao = 0.5 - (0.5 - 0.01) * max(0, min(1, (pior_r.fitness - 49)/(1000 - 49)))

        # Calcula magnitude de mutação adaptativa baseada no fitness do pior pai
        if pior_r.fitness > 700:
            magnitude_mut = random.uniform(0.05, 0.2)
        elif pior_r.fitness > 500:
            magnitude_mut = random.uniform(0.1, 0.4)
        elif pior_r.fitness > 200:
            magnitude_mut = random.uniform(0.2, 0.5)
        else:
            magnitude_mut = random.uniform(0.5, 0.8)
        # Aplica mutação nos genes do filho
        genes_filho = mutacao(genes_filho, taxa_mutacao=taxa_mutacao, magnitude=magnitude_mut)

        # Posiciona nova raposa em posição aleatória sem obstáculo
        x = random.randint(0, LARGURA_TELA // TAMANHO_CELULA - 1)
        y = random.randint(0, ALTURA_TELA // TAMANHO_CELULA - 1)

        if (x, y) not in obstaculos:
            raposa_nova = Raposa(x, y, imagem=imagem_raposa)
            raposa_nova.genes = genes_filho
            raposas.append(raposa_nova)
        
    return raposas

def gerar_comida(qtd, obstaculos=set()):
    """
    Gera um conjunto de posições aleatórias para comida (milho),
    evitando posições que contenham obstáculos.

    Args:
        qtd (int): Quantidade de posições de comida a gerar.
        obstaculos (set of tuples): Conjunto de posições (x, y) proibidas.

    Returns:
        set: Conjunto de posições (x, y) onde a comida foi colocada.
    """
    comida = set()
    while len(comida) < qtd:
        x = random.randint(0, LARGURA_TELA // TAMANHO_CELULA - 1)
        y = random.randint(0, ALTURA_TELA // TAMANHO_CELULA - 1)
        if (x, y) not in obstaculos:
            comida.add((x, y))
    return comida
