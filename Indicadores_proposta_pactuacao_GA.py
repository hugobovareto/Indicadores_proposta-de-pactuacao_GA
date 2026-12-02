'''
Informações para preenchimento de apresentação de indicadores para proposta de pactuação do GA 2.0 - GARN

Indicadores pedidos:
# matrículas gerais
# escolas da rede estadual
# Regionais/ DIRECs
# Municípios
Matrículas por modalidade
# Unidades Anexas
# Unidades na regional com mais escolas
% matrículas no EF II
% matrículas no regular noturno
% em distorção idade-série (EF/EM)
% de turmas com mais de 15 estudantes
% de turmas com mais de 40 estudantes
# escolas com alta complexidade de gestão
Ideb 2021, 2023 e 2025
Abandono 2021, 2023 e 2025
Reprovações 2021, 2023 e 2025
Risco de Abandono
Risco de Reprovação
Estudante com ao menos 1 componentes abaixo da média
Média de Frequência dos estudantes
Proficiência por nível
Habilidades em defasagem de acordo com as avaliações diagnósticas de 2026
Equidade: INSE
Equidade: PPI
Distorção Idade-Série
% INSE baixo
% PPI
Infraestrutura física da rede
Transporte Escolar e Alimentação
Conectividade: internet e banda larga
Tipificação das escolas



'''
# Importação das bibliotecas
import pandas as pd
import glob
import os
from tqdm import tqdm  # Para barra de progresso
import numpy as np
import warnings
warnings.filterwarnings('ignore')
from datetime import datetime
import matplotlib.pyplot as plt



# Carregar as 3 bases de dados:
# RELATÓRIO GERAL DE MATRÍCULAS
# Ler os dados do relatório geral de matrículas do SigEduc:
df_matriculas = pd.read_excel(r"C:\Users\hugob\Downloads\20261130_Relatório Geral de Estudantes - Matrículas.xlsx", skiprows=2)


# RELATÓRIO DE NOTAS DOS ESTUDANTES
# caminho da pasta onde estão os arquivos
pasta = r"C:\Users\hugob\Downloads\Notas"

# lista todos os arquivos .xlsx da pasta
arquivos = glob.glob(os.path.join(pasta, "*.xlsx"))

# lista para armazenar os dataframes
dfs = []

for arquivo in tqdm(arquivos, desc="Processando arquivos"):
    # lê cada arquivo, pulando as 2 primeiras linhas
    df_unico = pd.read_excel(arquivo, skiprows=2)
    dfs.append(df_unico)

# concatena todos em um único dataframe
df_notas = pd.concat(dfs, ignore_index=True)


# RELATÓRIO DE FREQUÊNCIA DOS ESTUDANTES
# caminho da pasta onde estão os arquivos
pasta = r"C:\Users\hugob\Downloads\Frequencia - Estudantes"

# lista todos os arquivos .xlsx da pasta
arquivos = glob.glob(os.path.join(pasta, "*.xlsx"))

# lista para armazenar os dataframes
dfs = []

for arquivo in tqdm(arquivos, desc="Processando arquivos"):
    # lê cada arquivo, pulando as 2 primeiras linhas
    df_unico = pd.read_excel(arquivo, skiprows=4)
    dfs.append(df_unico)

# concatena todos em um único dataframe
df_frequencia = pd.concat(dfs, ignore_index=True)

# Nº de matrículas gerais
# Excluir as linhas com valores de 'SITUAÇÃO' = 'TRANSFERIDO', 'CANCELADO' e 'FALECIDO'
df_matriculas = df_matriculas[~df_matriculas['SITUAÇÃO'].isin(['TRANSFERIDO', 'CANCELADO', 'FALECIDO'])]

# Contagem de CPFs únicos
df_matriculas['CPF'].nunique()

# Nº de escolas da rede estadual
df_matriculas['CÓDIGO INEP ESCOLA'].nunique()


# Nº de Regionais/ DIRECs
df_matriculas['DIREC'].nunique()


# Nº de Municípios
df_matriculas['MUNICÍPIO'].nunique()

# Nº de unidades anexas (escolas anexas em povoados) - não tenho essa informação


# Matrículas por modalidade
# Criar coluna 'ETAPA_RESUMIDA' baseada na 'ETAPA DE ENSINO' original

ensino_fundamental = [
    'ENSINO FUNDAMENTAL',
    'ENSINO FUNDAMENTAL - MULTISSERIADA',
    'PROJETO CAMINHOS DE APRENDIZAGENS: AVEXADAS PARA APRENDER'
]

ensino_medio = [
    'ENSINO MÉDIO POTIGUAR',

]

eja = [
    'CEJA ENSINO FUNDAMENTAL',
    'EJA - ENSINO MÉDIO',
    'EJA - ENS FUNDAMENTAL - 2º SEGMENTO ANUAL',
    'CEJA ENSINO MEDIO',
    'EJA - ENS FUNDAMENTAL - 1º SEGMENTO ANUAL',
    'CURSO TÉCNICO DE NÍVEL MÉDIO EM ADMINISTRAÇÃO NA FORMA ARTICULADA INTEGRADA A EDUCAÇÃO DE JOVENS E ADULTOS - EJATEC',
    'TÉCNICO DE NÍVEL MÉDIO EM ADMINISTRAÇÃO NA FORMA ARTICULADA INTEGRADA À EDUCAÇÃO DE JOVENS E ADULTOS - EJATEC',
    'CURSO TÉCNICO DE NÍVEL MÉDIO EM LOGÍSTICA NA FORMA ARTICULADA INTEGRADA A EDUCAÇÃO DE JOVENS E ADULTOS - EJATEC',
    'ENSINO MÉDIO - EDUCAÇÃO DE JOVENS E ADULTOS',
    'FUNDAMENTAL ANOS INICIAIS - EJA',
    'ENSINO FUND. 1º SEGMENTO (ANOS INICIAIS) - EDUCAÇÃO DE JOVENS E ADULTOS',
    'ENSINO FUND. 2º SEGMENTO (ANOS FINAIS) - EDUCAÇÃO DE JOVENS E ADULTOS',
    'ENSINO MÉDIO - EJA',
    'FUNDAMENTAL ANOS FINAIS - EJA'
]

educacao_especial = [
    'EDUCAÇÃO ESPECIAL'
]

condicoes = [
    df_matriculas['ETAPA DE ENSINO'].isin(ensino_fundamental),
    df_matriculas['ETAPA DE ENSINO'].isin(ensino_medio),
    df_matriculas['ETAPA DE ENSINO'].isin(eja),
    df_matriculas['ETAPA DE ENSINO'].isin(educacao_especial),
]

nomes_grupos = [
    'Ensino Fundamental',
    'Ensino Médio',
    'EJA',
    'Educação Especial'
]

df_matriculas['ETAPA_RESUMO'] = np.select(condicoes, nomes_grupos, default='EPT')

# Gráfico de barras verticiais com a quantidade de matrículas por modalidade
matriculas_por_modalidade = df_matriculas.groupby('ETAPA_RESUMO')['CPF'].nunique().reset_index(name='QTD_MATRICULAS')

# Gráfico de barras verticais
# Ordena da maior para a menor quantidade (opcional)
df_plot = matriculas_por_modalidade.sort_values('QTD_MATRICULAS', ascending=False)

fig, ax = plt.subplots(figsize=(10, 6))

barras = ax.bar(
    df_plot['ETAPA_RESUMO'],
    df_plot['QTD_MATRICULAS'],
    color='#1f77b4',
    width=0.6
)

# Rótulos formatados com separador de milhar e posicionados no topo interno
rotulos = [f'{v:,.0f}'.replace(',', '.') for v in df_plot['QTD_MATRICULAS']]
ax.bar_label(
    barras,
    labels=rotulos,
    label_type='edge',
    padding=-18,          # Valor negativo empurra o texto para dentro da barra
    color='white',
    fontweight='bold',
    fontsize=10
)

ax.set_title('Matrículas por Etapa de Ensino', fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Etapa de Ensino', fontsize=11)
ax.set_ylabel('Quantidade de Matrículas', fontsize=11)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.xticks(rotation=25, ha='right')
plt.tight_layout()
plt.show()


# Unidades na regional com mais escolas
tabela_escolas_direc = (
    df_matriculas
    .groupby('DIREC', dropna=False)['CÓDIGO INEP ESCOLA']
    .nunique()
    .reset_index(name='QTD_ESCOLAS')
    .sort_values(by='DIREC')
)

tabela_escolas_direc


# % matrículas no EF II
# Total de matriculas
total_matriculas = df_matriculas['CPF'].nunique()

series_alvo = ['6º ANO', '7º ANO', '8º ANO', '9º ANO', 'TURMA II (8° E 9° ANOS)']

filtro = df_matriculas['SÉRIE'].str.strip().str.upper().isin(series_alvo)

# Total de matrículas únicas (evita dupla contagem se houver linhas repetidas)
anos_finais_matriculas = df_matriculas.loc[filtro, 'MATRÍCULA'].nunique()

anos_finais_matriculas/total_matriculas * 100


# % matrículas no regular noturno
# NOTURNO
turmas_noturnas = ['EMPN1A', 
                   'EMPN1B',
                   'EMPN1C',
                   'EMPN1D',
                   'EMPN2A',
                   'EMPN2B',
                   'EMPN2C',
                   'EMPN2D',
                   'EMPN3A',
                   'EMPN3B',
                   'EMPN3C',
                   'EMPN3D']

# Matrículas dos estudantes noturnos
df_matriculas_noturno = df_matriculas[df_matriculas['TURMA'].isin(turmas_noturnas)]

# Total de matrículas únicas (evita dupla contagem se houver linhas repetidas)
noturno_matriculas = df_matriculas_noturno['MATRÍCULA'].nunique()

noturno_matriculas/total_matriculas * 100


# % em distorção idade-série (EF/EM)
# importar os dados do termômetro de frequência e notas (tem a IDADE)
df_termometro = pd.read_excel(r"D:\Scripts_Python\FGV\Indicadores_Fluxo_Rendimento_Frequencia\20261130_Indicadores_Fluxo_Rendimento_Frequencia.xlsx", sheet_name='Base fonte')

# criar coluna 'IDADE_ADEQUADA' de acordo com a série do estudante
mapa_idade = {
    '6º ANO': 11,
    '7º ANO': 12,
    '8º ANO': 13,
    '9º ANO': 14,
    '1ª SÉRIE': 15,
    '2ª SÉRIE': 16,
    '3ª SÉRIE': 17,
}

serie_norm = (
    df_termometro['SÉRIE']
    .astype('string')
    .str.strip()
    .str.upper()
    .str.replace('°', 'º', regex=False)
)

df_termometro['IDADE_ADEQUADA'] = serie_norm.map(mapa_idade).astype('Int64')

# Criar coluna 'DISTORCAO_IDADE_SERIE' para identificar se o estudante está em distorção idade-série (2 ou mais anos de diferenca entre a idade a idade adequada)
df_termometro['DIFERENCA_IDADE'] = df_termometro['IDADE'] - df_termometro['IDADE_ADEQUADA']
df_termometro['DISTORCAO_IDADE_SERIE'] = df_termometro['DIFERENCA_IDADE'] >= 2

df_alunos = (
    df_termometro
    .dropna(subset=['MATRÍCULA'])
    .drop_duplicates(subset=['MATRÍCULA'])
)

total_alunos = len(df_alunos)
qtd_distorcao = df_alunos['DISTORCAO_IDADE_SERIE'].sum()
perc_distorcao = df_alunos['DISTORCAO_IDADE_SERIE'].mean() * 100

print(f'Estudantes únicos: {total_alunos:,}'.replace(',', '.'))
print(f'Em distorção (True): {qtd_distorcao:,}'.replace(',', '.'))
print(f'Percentual de distorção: {perc_distorcao:.2f}%')


# % de turmas com menos de 15 estudantes
# Conta CPFs únicos por turma (descarta ID_TURMA nulo para não aglutinar alunos sem enturmação)
cpfs_por_turma = (
    df_matriculas
    .dropna(subset=['ID_TURMA'])
    .groupby('ID_TURMA')['CPF']
    .nunique()
)

total_turmas = len(cpfs_por_turma)
turmas_menos_15 = (cpfs_por_turma < 15).sum()
perc_menos_15 = (cpfs_por_turma < 15).mean() * 100

print(f'Total de turmas: {total_turmas:,}'.replace(',', '.'))
print(f'Turmas com menos de 15 CPFs únicos: {turmas_menos_15:,}'.replace(',', '.'))
print(f'Percentual: {perc_menos_15:.2f}%')


# % de turmas com mais de 40 estudantes
turmas_mais_40 = (cpfs_por_turma > 40).sum()
perc_mais_40 = (cpfs_por_turma > 40).mean() * 100

print(f'Total de turmas: {total_turmas:,}'.replace(',', '.'))
print(f'Turmas com mais de 40 CPFs únicos: {turmas_mais_40:,}'.replace(',', '.'))
print(f'Percentual: {perc_mais_40:.2f}%')

# Nº de escolas com alta complexidade de gestão
'''Dados de Complexidade de Gestão do INEP de 2025: 31 escolas estaduais do RN com nível 6 em complexidade de gestão (5,3%)'''


# Ideb 2021, 2023 e 2025



# Fluxo 2021, 2023 e 2025


# Proficiencia 2021, 2023 e 2025







# Abandono 2021, 2023 e 2025
# Reprovações 2021, 2023 e 2025
# Risco de Abandono
# Risco de Reprovação
# Estudante com ao menos 1 componentes abaixo da média
# Média de Frequência dos estudantes
# Proficiência por nível
# Habilidades em defasagem de acordo com as avaliações diagnósticas de 2026
# Equidade: INSE
# Equidade: PPI
# Distorção Idade-Série
# % INSE baixo











































