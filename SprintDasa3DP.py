import random
from datetime import date, timedelta

# Funcoes de ordenacao
def quicksort(dados, chave):
    if len(dados) <= 1:
        return dados
    pivo = dados[-1][chave]
    menores, iguais, maiores = [], [], []
    for elem in dados:
        if elem[chave] < pivo:
            menores.append(elem)
        elif elem[chave] > pivo:
            maiores.append(elem)
        else:
            iguais.append(elem)
    return quicksort(menores, chave) + iguais + quicksort(maiores, chave)

def mergesort(dados, chave):
    if len(dados) <= 1:
        return dados
    meio = len(dados) // 2
    esquerda = mergesort(dados[:meio], chave)
    direita = mergesort(dados[meio:], chave)
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if esquerda[i][chave] < direita[j][chave]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

# Funcoes de busca
def busca_sequencial(lista, nome):
    print(f"\nBuscando '{nome}' com busca sequencial")
    for registro in lista:
        if registro['nome'].lower() == nome.lower():
            print(f"   Encontrado: {registro}")
            return registro
    print("   Nao encontrado.")
    return None

def busca_binaria(lista, nome):
    print(f"\nBuscando '{nome}' com busca binaria")
    ordenada = sorted(lista, key=lambda x: x['nome'].lower())
    ini, fim = 0, len(ordenada) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        atual = ordenada[meio]['nome'].lower()
        if atual == nome.lower():
            print(f"   Encontrado: {ordenada[meio]}")
            return ordenada[meio]
        elif atual < nome.lower():
            ini = meio + 1
        else:
            fim = meio - 1
    print("   Nao encontrado.")
    return None

# Programa principal
if __name__ == "__main__":
    historico = []
    fila = []
    pilha = []

    # 7 tipos de insumos
    insumos = ["Luva", "Seringa", "Reagente", "Mascara", "Alcool", "Agulha", "Algodao"]

    print("Simulacao de consumo de insumos (30 dias)")
    hoje = date.today()

    for d in range(30):
        data_registro = hoje - timedelta(days=d)
        consumos_no_dia = random.randint(1, 4)
        for _ in range(consumos_no_dia):
            item = random.choice(insumos)
            quantidade = random.randint(1, 100)
            validade = data_registro + timedelta(days=random.randint(60, 365))
            registro = {
                'nome': item,
                'qtd': quantidade,
                'validade': validade,
                'data': data_registro
            }
            historico.append(registro)
            fila.append(registro)
            pilha.append(registro)

    print("\n1) Estruturas de dados (Fila e Pilha)")
    print("Fila (primeiros registros):")
    for i, elem in enumerate(fila[:7]):
        print(f"   {i+1}. {elem}")

    print("Pilha (ultimos registros):")
    for i, elem in enumerate(reversed(pilha[-7:])):
        print(f"   {i+1}. {elem}")

    print("\n2) Estruturas de busca")
    busca_sequencial(historico, "Seringa")
    busca_binaria(historico, "Mascara")
    busca_sequencial(historico, "Kit de Sutura")

    print("\nOrdenando por quantidade (Quick Sort):")
    ordenado_qtd = quicksort(historico, 'qtd')
    for elem in ordenado_qtd[:7]:
        print(f"   {elem['qtd']} - {elem['nome']}")

    print("\nOrdenando por validade (Merge Sort):")
    ordenado_validade = mergesort(historico, 'validade')
    for elem in ordenado_validade[:7]:
        print(f"   {elem['validade']} - {elem['nome']}")


