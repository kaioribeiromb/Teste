# ---------| HITBOX |---------
# são as caixas de colisões do mapa (inicialmente)
# são onde milhos não são gerados, galinhas, raposas e nem pintinhos andam
# no decorrer do código são adiconadas as entidades para que haja colisões
# Funcional para o mapa do galinheiro

obstaculos = {(0, 0)}
for i in range(20):
    for ii in range(4):
        obstaculos.add((i, ii))
    obstaculos.add((i, 14))

for i in range(4, 14):
    obstaculos.add((0, i))
    obstaculos.add((19, i))

for i in range(8):
    obstaculos.add((i, 13))
    obstaculos.add((i + 12, 13))

for i in range(6, 14):
    obstaculos.add((i, 4))
    obstaculos.add((i, 5))

for i in range(6, 15):
    obstaculos.add((i, 11))
