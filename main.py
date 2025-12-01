# Bloco 01

import pandas as pd
import numpy as np

dados_sujos = {
    "Cliente": ["Ana", "Bruno", "Ana", "Carlos", "Diana", "Bruno"],
    "Idade": [25, np.nan, 25, 35, 40, np.nan],
    "Compras": [100.0, 200.0, 100.0, np.nan, 500.0, 200.0]
}
df = pd.DataFrame(dados_sujos)
print("--- DataFrame Original ---")
print(df)

print(df.duplicated().sum())
df.drop_duplicates(inplace=True)
print(df)

print(df.isnull().sum())

df["Idade"].fillna(df["Idade"].mean(), inplace=True)
df["Compras"].fillna(0.0, inplace=True)
print(df)

# Bloco 02 

import pandas as pd
dados_loja = {
    "Data": ["01/01/2024", "02/01/2024", "03/01/2024"],
    "Produto": ["  Teclado  ", "MOUSE", "monitor"],
    "Valor": ["R$ 150,00", "R$ 50,50", "R$ 1.200,00"]
}
df = pd.DataFrame(dados_loja)
print("--- Antes ---")
print(df)
print(df.info()) # Note que 'Valor' aparece como 'object' (texto)

df["Produto"] = df["Produto"].str.strip().str.title()

df["Valor"] = df["Valor"].str.replace("R$ ", "", regex=False).str.replace(".","").str.replace(",", ".")
df["Valor"] = df["Valor"].astype(float)

# Bloco 03

import pandas as pd
dados = {
    "Horas_Estudo": [1, 2, 3, 4, 5, 10, 12],
    "Nota_Prova": [1.5, 2.5, 4.0, 5.5, 7.0, 9.5, 10.0]
}
df = pd.DataFrame(dados)
print(df.corr())
df.plot(kind='scatter', x="Horas_Estudo", y="Nota_Prova")
df.to_csv("notas_finais.csv", index=False)