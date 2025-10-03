def nota_teoria (T1, T2):
    T1 = cambiar_nota_cero(T1)
    T2 = cambiar_nota_cero(T2)
    return (T1 + T2)/2

def cambiar_nota_cero (valor):
    if valor is None:
        valor = 0
    return valor

def nota_cuatrimestre(T1, T2, P1):
    T1 = cambiar_nota_cero(T1)
    T2 = cambiar_nota_cero(T2)
    P1 = cambiar_nota_cero(P1)
    if nota_teoria(T1, T2) >= 4:
        nota = T1*0.15 + T2*0.15 + P1*0.7
    
    else:
        nota = 0
    
    return nota

def nota_continua (notas_teoria, notas_practica):
    c1 = nota_cuatrimestre(notas_teoria[0], notas_teoria[1], notas_practica[0])
    c2 = nota_cuatrimestre(notas_teoria[2], notas_teoria[3], notas_practica[1])

    if c1 < 5 and c2 < 5:
        nota = 0
    elif c1 < 5 and c2 >= 5:
        nota = c2/2
    elif c1 >= 5 and c2 < 5:
        nota = c1/2
    else:
        nota = (c1 + c2)/2
    
    return nota