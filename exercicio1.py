import pandas as pd
import numpy as np

dados = {
    "nome": ["Carlos", "João", "Pedro", "Lucas", "Marcos", "André"],
    "idade": [18, 22, 25, 30, 35, 40],
    "peso": [60, 65, 70, 75, 80, 85],
    "altura": [1.65, 1.70, 1.75, 1.78, 1.80, 1.85]
}

df = pd.DataFrame(dados)

#mostrar as 3 primeiras linhas do DataFrame
#print(df.head(3))
#print(df.columns[1])
#print(df.columns[3])
#print(df.describe())
#print(df.isnull().sum())
#print(df)

x = df[["idade", "altura"]]
y = df["peso"]

print("FEATURES (X):")
print(x)

print("\nLABEL (y):")
print(y)