def la_receta_fen_valida(receta):
    partes = receta.split() 
    
    if len(partes) != 6:
        return False

    return (comprobar_piezas(partes[0]) and
            comprobar_turno(partes[1]) and
            comprobar_enroque(partes[2]) and
            comprobar_passant(partes[3]) and
            comprobar_contador(partes[4]) and
            comprobar_movimiento(partes[5]))


def comprobar_piezas(piezas):
    filas = piezas.split('/')
    if len(filas) != 8:
        return False
    
    for fila in filas:
        cuenta = 0
        for char in fila:
            if char in '12345678':
                cuenta += int(char)
            elif char in 'pnbrqkPNBRQK':
                cuenta += 1
            else:
                return False
        if cuenta != 8:
            return False
    return True


def comprobar_turno(turno):
    return turno == 'w' or turno == 'b'


def comprobar_enroque(enroque):
    if enroque == '-':
        return True
    for char in enroque:
        if char not in 'KQkq':
            return False
    return True


def comprobar_passant(passant):
    if passant == '-':
        return True
    if len(passant) != 2:
        return False
    return passant[0] in 'abcdefgh' and passant[1] in '36'


def comprobar_contador(contador):
    try:
        return int(contador) >= 0
    except:
        return False


def comprobar_movimiento(movimiento):
    try:
        return int(movimiento) >= 1
    except:
        return False


# Probamos
fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
print(la_receta_fen_valida(fen))  # true
fen_malo = "rnbqkbnr/pppppppp/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
print(la_receta_fen_valida(fen_malo))  # False
