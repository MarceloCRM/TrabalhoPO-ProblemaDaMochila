import csv

def bestFit(p, v, c):
    itens = list(range(len(p)))

    itens.sort(key=lambda x: p[x], reverse=True)

    mochila = []
    valores = []
    pesoAtual = 0
    valorTotal = 0

    for j, i in enumerate(itens):
        if pesoAtual + p[i] <= c:
            mochila.append(1)
            valores.append(v[j])
            pesoAtual += p[i]
            valorTotal += v[i]
        else:
            mochila.append(0)

    return pesoAtual, valorTotal, c, mochila, valores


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

    peso, valor, capacidade, mochila, valores = bestFit(p, v, C)

    with open("desempenho.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"---------------------------ARQUIVO f{l} - BestFit------------------------------\n")
        arquivo.write(str(valores) + "\n")
        arquivo.write(str(mochila) + "\n")
        arquivo.write("valor: " + str(valor) + "\n")
        arquivo.write("Capacidade: " + str(capacidade) + "\n")
        arquivo.write("O peso é: " + str(peso) + "\n")
        arquivo.write("\n")
    