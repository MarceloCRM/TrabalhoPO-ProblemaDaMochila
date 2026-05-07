import csv
def calcV(x, p, v, C, vet):
    valor = 0
    peso = 0
    for i in vet:
        valor = valor + v[i]
        peso = peso + p[i]
    return valor if peso <= C else valor * (-1)

def divEConq(x, p, v, a, C, vet):
    if a == len(x):
        return vet
    else:
        l = vet[:a]
        r = vet[:a]
        r.append(a)
        vetl = divEConq(x, p, v, a+1, C, l)
        vetr = divEConq(x, p, v, a+1, C, r)
        vl = calcV(x, p, v, C, vetl)
        vr = calcV(x, p, v, C, vetr)
        return vetl if vl > vr else vetr
        

for l in range(1, 11):
    C = 0
    p  = []
    v = []

    with open(f'f{l}.csv', mode='r', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)
        for i, linha in enumerate(leitor):
            if i == 0:
                C = float(linha[1])
            else:
                p.append(float(linha[0]))
                v.append(float(linha[1]))

    m = [0 for _ in range(len(p))]

    vet = divEConq(m, p, v, 0, C, [])
    peso = 0

    for j in vet:
        m[j] = 1
        peso = peso + p[j]
        

    with open("desempenho.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"---------------------------ARQUIVO f{l} - Solução Exata------------------------------\n")
        arquivo.write(str(vet) + "\n")
        arquivo.write(str(m) + "\n")
        arquivo.write("valor: " + str(calcV(m, p, v, C, vet)) + "\n")
        arquivo.write("Capacidade: " + str(C) + "\n")
        arquivo.write("O peso é: " + str(peso) + "\n")
        arquivo.write("\n")

