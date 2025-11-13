import seaborn as sbn
import matplotlib.pyplot as plt
import pandas as pd

dados = {
    "Região":["Sul", "Sudeste", "Centro-Oeste", "Nordeste", "Norte"],
    "Vendas":[4500,4000,2200,6100,1800]
}

df = pd.DataFrame(dados)

dados = sbn.barplot(data=df,x="Região", y="Vendas")

plt.title("Vendas por região")
plt.show()

