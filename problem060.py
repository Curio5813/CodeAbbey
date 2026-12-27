from csv import reader


def sweet_harvest():
    """
    Aqui está uma variação de outra tarefa popular para praticar a abordagem de
    programação dinâmica (embora, claro, precisa algoritmo não é explicado por
    estas palavras).
    11 5 3 17 2 13 19 7

    O Coelho vai atravessar o rio. Há uma cadeia reta de pequenas ilhas através do
    fluxo e o animal deve saltar de um para o outro porque certamente não podia nadar.

    Em cada uma das ilhas há alguns doces. Quando o Coelho chega à nova ilha, recolhe
    todos os doces aqui.

    No entanto, o Coelho não poderia saltar diretamente para a próxima ilha na cadeia -
    é muito forte para fazer saltos curtos. Então, em vez disso, pode saltar sobre uma
    ou duas ilhas (ou seja, do 1stpor exemplo para 3rdou 4thmas não para 2ndou 5the
    mais adiante). Também o Coelho não podia saltar para trás.

    Você pode ver a amostra do caminho do Coelho no desenho acima. Visita 1st, 3rd, 6the
    8thilhas e coleciona:

    11 + 3 + 13 + 7 = 34

    a quantidade de 34doces. Obviamente, ele poderia fazer melhor se o caminho for
    escolhido com mais sabedoria.

    Sua tarefa é escolher o melhor caminho para Coelho sobre a cadeia de ilhas - ou seja,
    maximizar a quantidade de os doces recolhidos. Note que Coelho começa de 1stilha e
    termina qualquer um dos Nthou (N-1)thonde Né o número total de ilhas (porque a partir
    destes dois ele vai necessariamente saltar imediatamente para o outro banco).

    Os dados de entrada conterão o número de casos de teste na primeira linha.
    As próximas linhas contêm um caso de teste cada - ou seja, uma cadeia de ilhas,
    descrita pela matriz de números - quantidades de doces em cada ilha.
    A resposta deve conter a quantidade máxima possível de doces reunidos para cada caso
    de teste.

    Exemplo:

    input data:
    2
    11 5 3 17 2 13 19 7
    9 7 12 7 16 3 7 17 14 13 4 6 11 6 3 3 5 4 11 3 15 12 14 2 15 19 11 12

    answer:
    48 157

    :return:
    """
    arq = open("problem060.csv")
    linhas = list(reader(arq, delimiter=" "))
    arq.close()

    for linha in linhas:
        if len(linha) <= 1:
            continue

        doces = []
        for texto in linha:
            doces.append(int(texto))
        n = len(doces)

        total = list(doces)
        total[1] = 0
        for i in range(2, n):
            if i == 2:
                total[i] += total[0]
            else:
                if total[i - 2] > total[i - 3]:
                    total[i] += total[i - 2]
                elif total[i - 3] > total[i - 2]:
                    total[i] += total[i - 3]

        print(max(total), end=" ")


sweet_harvest()
