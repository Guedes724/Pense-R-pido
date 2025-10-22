for i in range(1):
    ld = int(input(f"Digite o 1 lado:"))
    ld2 = int(input(f"Digite o 2 lado:"))
    ld3 = int(input(f"Digite o 3 lado:"))
    if ld + ld2 > ld3:
        if ld == ld2 == ld3:
            print("Triângulo Equilátero!")
        elif ld == ld2 or ld2 == ld3 or ld3 == ld2 or ld == ld3:
            print("Triangulo Isósceles!")
        else:
            print("Triangulo Escaleno!")
    else:
        print("Não é possivel formar um Triangulo!")