import pandas as pd
import matplotlib.pyplot as plt

# LEITURA DO ARQUIVO CSV E GUARDA NA VARIÁVEL df (DATAFRAME = TABELA DE DADOS)
df = pd.read_csv("dados/chamados.csv")

# ── INDICADORES NO TERMINAL ──────────────────────────────────────────

# CONTA QUANTAS LINHAS TEM A TABELA, OU SEJA, QUANTOS CHAMADOS EXISTEM
total = len(df)

# CALCULA A MÉDIA DE HORAS PARA RESOLUÇÃO E ARREDONDA PARA 1 CASA DECIMAL
tempo_medio = df["tempo_resolucao_horas"].mean().round(1)

# FILTRA APENAS OS CHAMADOS COM PRIORIDADE "ALTA" E CONTA QUANTOS SÃO
alta_prioridade = len(df[df["prioridade"] == "Alta"])

# EXIBE OS INDICADORES NO TERMINAL DE FORMA ORGANIZADA
print("===== DASHBOARD DE CHAMADOS DE TI =====")
print(f"Total de chamados:           {total}")
print(f"Tempo médio de resolução:    {tempo_medio}h")
print(f"Chamados de alta prioridade: {alta_prioridade}")
print("========================================")

# ── GRÁFICOS ─────────────────────────────────────────────────────────

# CRIA UMA JANELA DE GRÁFICOS COM 1 LINHA E 2 COLUNAS, E DEFINE O TAMANHO DA JANELA
fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# TITULO GERAL DA JANELA DE GRÁFICOS
fig.suptitle("Dashboard de Chamados de TI", fontsize=14)

# GRÁFICO 1 — QANTIDADE DE CHAMADOS POR CATEGORIA
categoria = df["categoria"].value_counts()  # CONTA CADA CATEGORIA E SUA QUANTIDADE DE CHAMADOS
axs[0].bar(categoria.index, categoria.values, color="#1A3A5C")  # gráfico de barras
axs[0].set_title("Chamados por Categoria")  # TITULO DO GRÁFICO
axs[0].set_xlabel("Categoria")              # NOME DO EIXO X
axs[0].set_ylabel("Quantidade")            # NOME DO EIXO Y

# GRÁFICO 2 — TEMPO MÉDIO DE RESOLUÇÃO POR CATEGORIA
tempo = df.groupby("categoria")["tempo_resolucao_horas"].mean().round(1)  #AGRUPA POR CATEGORIA E CALCULA A MÉDIA DE HORAS DE RESOLUÇÃO PARA CADA CATEGORIA, ARREDONDANDO PARA 1 CASA DECIMAL  
axs[1].barh(tempo.index, tempo.values, color="#2563A8")  # GRAFICO DE BARRAS HORIZONTAIS
axs[1].set_title("Tempo Médio de Resolução (h)")  # TITULO DO GRÁFICO
axs[1].set_xlabel("Horas")                         # NOME DO EIXO X

# AJUSTA O ESPAÇAMENTO ENTRE OS GRÁFICOS PARA FICAR MAIS ORGANIZADO
plt.tight_layout()

# SALVA O GRÁFICO COMO IMAGEM PNG COM RESOLUÇÃO DE 150 DPI
plt.savefig("dashboard.png", dpi=150)

# ABRE O GRÁFICO NA TELA PARA VISUALIZAÇÃO
plt.show()

print("Gráfico salvo como 'dashboard.png'!")