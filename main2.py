import seaborn as sbn
import matplotlib.pyplot as plt
import pandas as pd
sbn.set_theme(style="ticks", palette="pastel")

dados = {
    "Cliente": ["Ana", "Bruno", "Carla", "Daniel", "Eduarda", "Felipe", "Gabriela", "Heitor"],
    "Satisfação": [8.5, 6.0, 9.0, 7.5, 8.0, 5.5, 9.5, 7.0],
    "Categoria": ["Premium", "Básico", "Premium", "Básico", "Premium", "Básico", "Premium", "Básico"]
}

df = pd.DataFrame(dados)

dados = sbn.boxplot(data=df,x="Satisfação",y="Cliente")


plt.title("Notas de satisfação de clientes")
plt.show()
