# README – Simulação de Consumo de Insumos

## Identificação do Grupo
- Turma: 2ESS
- Alunos:
  - Bento Rangel – RM559124
  - Larissa Pereira Biusse – RM564068
  - Thamiris Almeida – RM559155
  - Werbeth Nunes – RM559067

---

## Hipóteses e Dados Considerados
- Simula consumo diário de insumos em unidades de diagnóstico.
- Cada registro possui quantidade consumida, validade e data.
- 7 tipos de insumos: Luva, Seringa, Reagente, Máscara, Álcool, Agulha, Algodão.
- Foco na saída de materiais; sem entrada ou redistribuição.

---

## Documentação do Código
- **Funções de ordenação:**
  - `quicksort()` – Ordena por quantidade consumida.
  - `mergesort()` – Ordena por validade.
- **Funções de busca:**
  - `busca_sequencial()` – Procura um insumo no registro.
  - `busca_binaria()` – Busca em lista ordenada por nome.
- **Estruturas de dados:**
  - **Fila** – registra consumos na ordem cronológica.
  - **Pilha** – permite consultas dos últimos consumos.

---

## Objetivo
- Organizar dados de consumo de insumos de forma eficiente.
- Demonstrar uso de estruturas de dados e algoritmos clássicos.

---

## Funcionalidades
- Avaliar consumos por insumo e data.
- Consultar últimos consumos (Pilha) e ordem cronológica (Fila).
- Buscar insumos rapidamente.
- Ordenar insumos por quantidade ou validade.

---

## Técnicas Utilizadas
| Técnica | Aplicação |
|---|---|
| Dicionários | Representação de registros de consumo |
| Quicksort | Ordenação por quantidade |
| Mergesort | Ordenação por validade |
| Busca sequencial | Localização de insumos no registro |
| Busca binária | Localização rápida em lista ordenada |

---

## Exemplo de Saída
- Fila (primeiros 7 registros)
- Pilha (últimos 7 registros)
- Busca sequencial e binária de insumos
- Ordenação por quantidade e validade

---

## Como Executar
1. Salvar o arquivo como `README.md` ou abrir como markdown no VSCode.
2. Para ver o exemplo de execução do código Python, execute `SprintDasa3DP.py`:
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
