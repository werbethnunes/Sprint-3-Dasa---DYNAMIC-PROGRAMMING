# README – Simulacao de Consumo de Insumos

## Identificacao do Grupo
- Turma: 2ESS
- Alunos:
  - Bento Rangel – RM559124
  - Larissa Pereira Biusse – RM564068
  - Thamiris Almeida – RM559155
  - Werbeth Nunes – RM559067

## Hipoteses e Dados Considerados
- Simula consumo diario de insumos em unidades de diagnostico.
- Cada registro possui quantidade consumida, validade e data.
- 7 tipos de insumos: Luva, Seringa, Reagente, Mascara, Alcool, Agulha, Algodao.
- Foco na saida de materiais; sem entrada ou redistribuicao.

## Documentacao do Codigo
- Funcoes de ordenacao:
  - `quicksort()` – Ordena por quantidade consumida.
  - `mergesort()` – Ordena por validade.
- Funcoes de busca:
  - `busca_sequencial()` – Procura um insumo no registro.
  - `busca_binaria()` – Busca em lista ordenada por nome.
- Estruturas de dados:
  - Fila – registra consumos na ordem cronologica.
  - Pilha – permite consultas dos ultimos consumos.

## Objetivo
- Organizar dados de consumo de insumos de forma eficiente.
- Demonstrar uso de estruturas de dados e algoritmos classicos.

## Funcionalidades
- Avaliar consumos por insumo e data.
- Consultar ultimos consumos (Pilha) e ordem cronologica (Fila).
- Buscar insumos rapidamente.
- Ordenar insumos por quantidade ou validade.

## Tecnicas Utilizadas
| Tecnica | Aplicacao |
|---|---|
| Dicionarios | Representacao de registros de consumo |
| Quicksort | Ordenacao por quantidade |
| Mergesort | Ordenacao por validade |
| Busca sequencial | Localizacao de insumos no registro |
| Busca binaria | Localizacao rapida em lista ordenada |

## Exemplo de Saida
- Fila (primeiros 7 registros)
- Pilha (ultimos 7 registros)
- Busca sequencial e binaria de insumos
- Ordenacao por quantidade e validade

## Como Executar
1. Salvar o arquivo como `README.md` ou abrir como markdown no VSCode.
2. Para ver o exemplo de execucao do codigo Python, executar `SprintDasa3DP.py`:
```bash
python SprintDasa3DP.py
```
O terminal exibira:
- Estruturas de dados (Fila e Pilha)
- Resultados das buscas
- Insumos ordenados por quantidade e validade

---

Challenge DASA – DYNAMIC PROGRAMMING  
2º Ano – Engenharia de Software