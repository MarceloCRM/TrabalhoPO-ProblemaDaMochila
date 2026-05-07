import csv

def avaliaMochila(mochila, p, v, c):
    pesoAtual = 0
    valorTotal = 0

    for i in range(len(mochila)):
        if mochila[i] == 1:
            pesoAtual += p[i]
            valorTotal += v[i]

    if pesoAtual <= c:
        return pesoAtual, valorTotal

    return pesoAtual, valorTotal * (-1)

def subidaEncosta(p, v, c):
    mochila = [0 for _ in range(len(p))]
    pesoAtual, valorTotal = avaliaMochila(mochila, p, v, c)

    while True:
        melhorMochila = mochila[:]
        melhorPeso = pesoAtual
        melhorValor = valorTotal

        for i in range(len(p)):
            vizinho = mochila[:]
            vizinho[i] = 1 - vizinho[i]
            novoPeso, novoValor = avaliaMochila(vizinho, p, v, c)

            if novoValor > melhorValor:
                melhorMochila = vizinho[:]
                melhorPeso = novoPeso
                melhorValor = novoValor

        if melhorValor == valorTotal:
            break

        mochila = melhorMochila
        pesoAtual = melhorPeso
        valorTotal = melhorValor

    valores = []
    for i in range(len(mochila)):
        if mochila[i] == 1:
            valores.append(i)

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

    peso, valor, capacidade, mochila, valores = subidaEncosta(p, v, C)

    with open("desempenho.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"---------------------------ARQUIVO f{l} - Subida de Encosta------------------------------\n")
        arquivo.write(str(valores) + "\n")
        arquivo.write(str(mochila) + "\n")
        arquivo.write("valor: " + str(valor) + "\n")
        arquivo.write("Capacidade: " + str(capacidade) + "\n")
        arquivo.write("O peso é: " + str(peso) + "\n")
        arquivo.write("\n")
