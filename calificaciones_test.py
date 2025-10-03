from calificaciones import *

def test_nota_teoria (T1, T2):
    print("Vamos a calcular la nota media de la teoría")
    nota = nota_teoria(T1, T2)
    print(f"Tu nota media de {T1} y {T2} es: ", nota)

def test_nota_cuatrimestre(T1, T2, P1):
    print("Vamos a calcular tu nota de este cuatrimestre")
    nota = nota_cuatrimestre(T1, T2, P1)
    print(f"Tu nota es: {nota}")

def test_nota_continua(notas_teoria, notas_practica):
    print("Vamos a calcular tu nota contínua")
    nota = nota_continua(notas_teoria, notas_practica)
    print (f"Tu nota contínua es: {nota}")
if __name__ == "main":
    #test_nota_teoria(8.2 , 5.1)
    #test_nota_cuatrimestre(8.2, 5.1, 9.3)
    test_nota_continua((8.3, 4.5, 6.3, 8.6), (9.7, 8.1))