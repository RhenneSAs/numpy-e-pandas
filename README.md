# Preparação de Dados para ML com Pandas e NumPy

Script introdutório em Python que cria um conjunto de dados fictício de 6 pessoas usando **Pandas** e separa as variáveis de entrada (`X`, 2D) e o alvo (`y`, 1D) no formato esperado por bibliotecas como o **scikit-learn**.

## Estrutura do projeto

```text
.
├── main.py       # Script com criação do DataFrame e separação de X e y
└── README.md     # Esta documentação
Pré-requisitos
Python 3.9+

pandas

numpy

Instalação rápida:

Bash
pip install pandas numpy
Como executar
Bash
python main.py
O que o script faz
Cria o DataFrame (df) a partir de um dicionário com 6 registros e 4 colunas: nome, idade, peso e altura.

Mantém comandos de inspeção comentados (úteis para explorar o dataset):

df.head(3) — 3 primeiras linhas.

df.columns[1] e df.columns[3] — nomes das colunas por índice.

df.describe() — estatísticas descritivas das colunas numéricas.

df.isnull().sum() — contagem de valores ausentes.

Separa features e target:

x = df[["idade", "altura"]] — DataFrame 2D com shape (6, 2) (colchetes duplos preservam 2 dimensões para o X).

y = df["peso"] — Series 1D com shape (6,) usada como alvo.

Exibe x e y no terminal.

Saída esperada
Plaintext
FEATURES (X):
   idade  altura
0     18    1.65
1     22    1.70
2     25    1.75
3     30    1.78
4     35    1.80
5     40    1.85

LABEL (y):
0    60
1    65
2    70
3    75
4    80
5    85
Name: peso, dtype: int64
Próximos passos sugeridos
Dividir x e y em treino e teste com sklearn.model_selection.train_test_split.

Ajustar um modelo de regressão (ex.: LinearRegression) para prever peso a partir de idade e altura.


<ElicitationsGroup message="Quer evoluir esse script para um fluxo completo?">
  <Elicitation label="Adicionar treino e teste com scikit-learn" query="Atualize o script de preparo de dados com train_test_split e LinearRegression para prever peso"/>
  <Elicitation label="Limpar e refatorar o script" query="Refatore o script para usar funções, checagem de nulos e conversão explícita para numpy arrays"/>
