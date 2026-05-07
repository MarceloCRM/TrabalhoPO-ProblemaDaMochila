# Trabalho de Pesquisa Operacional

Projeto desenvolvido para estudar e comparar algoritmos aplicados ao **problema da mochila**.

O repositório reúne implementações em Python para diferentes estratégias de resolução, incluindo métodos heurísticos e uma solução exata, além dos arquivos de entrada, resultados obtidos e material de apoio para documentação do trabalho.

## Integrantes

- **Marcelo Cauan** - Matrícula `2023122094`
- **Weber Luna** - Matrícula `2023121504`

## Objetivo do Projeto

O objetivo deste trabalho é comparar o desempenho de diferentes algoritmos para o problema da mochila, observando principalmente o **valor total obtido em cada instância** sem ultrapassar a capacidade da mochila.

Foram considerados:

- uma **solução exata**, usada como referência ótima;
- heurísticas construtivas simples;
- uma heurística de **subida de encosta** baseada em vizinhança binária.

## Problema da Mochila

Cada arquivo de teste descreve:

- a **capacidade máxima** da mochila;
- uma lista de itens com **peso** e **valor**.

Cada solução é representada por um vetor binário:

- `1` indica que o item foi colocado na mochila;
- `0` indica que o item ficou de fora.

Exemplo:

```text
[1, 0, 1, 0]
```

Nesse caso, o primeiro e o terceiro itens foram selecionados.

## Algoritmos Implementados

### `solucaoExata.py`

Implementa uma busca exata por divisão e conquista, avaliando combinações possíveis para encontrar a melhor solução viável.

Características:

- encontra a solução ótima;
- serve como base de comparação para os demais algoritmos;
- tende a ter custo computacional maior.

### `firstFit.py`

Heurística construtiva simples. Percorre os itens na ordem em que aparecem no arquivo e adiciona cada item se ele ainda couber na mochila.

Características:

- implementação simples;
- execução rápida;
- qualidade da solução depende bastante da ordem dos itens.

### `bestFit.py`

Ordena os itens por peso em ordem decrescente e tenta inserir os itens nessa ordem.

Características:

- prioriza itens mais pesados primeiro;
- pode preencher a mochila com poucos itens grandes;
- nos testes do projeto, teve desempenho inferior às demais heurísticas.

### `worstFit.py`

Ordena os itens por peso em ordem crescente e tenta inserir os itens nessa ordem.

Características:

- prioriza itens mais leves;
- pode aproveitar melhor o espaço em alguns casos;
- teve desempenho intermediário no conjunto de testes.

### `subidaEncosta.py`

Implementa o algoritmo de **subida de encosta** com representação binária da mochila.

Funcionamento:

- a solução inicial é a mochila vazia;
- cada vizinho é gerado invertendo **um único bit** da solução atual;
- todos os vizinhos são avaliados;
- o algoritmo escolhe o **melhor vizinho**;
- o processo continua até encontrar um **máximo local**.

Regra de avaliação:

- se a mochila respeita a capacidade, seu valor é o somatório dos itens escolhidos;
- se a capacidade for ultrapassada, o valor da solução é multiplicado por `-1`, tornando-a pior que qualquer solução viável positiva.

## Estrutura do Repositório

```text
.
|-- bestFit.py
|-- firstFit.py
|-- worstFit.py
|-- solucaoExata.py
|-- subidaEncosta.py
|-- f1.csv ... f10.csv
|-- desempenho.txt
|-- analiseDesempenhoMochila.txt
|-- Relatorio_Mochila_ABNT.docx
|-- README.md
```

## Arquivos de Entrada

Os arquivos `f1.csv` até `f10.csv` armazenam as instâncias do problema.

Formato esperado:

- primeira linha: dados da capacidade;
- demais linhas: `peso,valor` de cada item.

Exemplo:

```csv
10,269
55,95
10,4
47,60
```

## Saídas do Projeto

### `desempenho.txt`

Arquivo com os resultados gerados pelos algoritmos.

Cada bloco contém:

- instância analisada;
- itens escolhidos;
- vetor binário da mochila;
- valor total obtido;
- capacidade;
- peso final da solução.

### `analiseDesempenhoMochila.txt`

Texto com a análise comparativa entre os algoritmos aplicados ao problema da mochila.

### `Relatorio_Mochila_ABNT.docx`

Documento em Word com:

- cabeçalho contendo os nomes dos alunos e matrículas;
- formatação acadêmica em padrão ABNT básico;
- dados do `desempenho.txt`;
- análise e comparação dos algoritmos.

## Como Executar

### Requisitos

- Python 3

### Executando os algoritmos

No terminal, execute individualmente os scripts desejados:

```powershell
py solucaoExata.py
py firstFit.py
py bestFit.py
py worstFit.py
py subidaEncosta.py
```

Os resultados serão adicionados ao arquivo `desempenho.txt`.

Observação:

- como os scripts escrevem em modo de append, o arquivo `desempenho.txt` pode acumular execuções repetidas.
- se quiser gerar uma nova comparação limpa, é recomendável limpar o conteúdo do arquivo antes de rodar novamente os algoritmos.

## Resumo dos Resultados

No conjunto de dados atualmente registrado em `desempenho.txt`, a classificação final ficou:

1. `Solução Exata` - `13128.395245`
2. `Subida de Encosta` - `13112.395245`
3. `FirstFit` - `12757.512924`
4. `worstFit` - `12696.333963`
5. `BestFit` - `11995.433637`

Principais conclusões:

- a **Solução Exata** apresentou o melhor resultado geral;
- entre as heurísticas, a **Subida de Encosta** foi a melhor;
- a Subida de Encosta ficou apenas `16.0` pontos abaixo da solução ótima no total acumulado;
- `BestFit` foi o algoritmo com pior desempenho no conjunto atual.

## Observações Importantes

- A comparação registrada no projeto foi feita com base na **qualidade da solução encontrada**.
- O arquivo `desempenho.txt` não registra **tempo de execução**, então a análise não compara custo computacional diretamente.
- Os nomes `bestFit` e `worstFit` foram mantidos conforme a nomenclatura usada no projeto.

## Possíveis Melhorias

- registrar tempo de execução de cada algoritmo;
- calcular métricas automáticas de comparação;
- reorganizar os scripts para evitar repetição de código;
- exportar resultados em tabela;
- adicionar gráficos de comparação;
- permitir escolha da instância por linha de comando.

## Licença

Este projeto foi desenvolvido para fins acadêmicos.
