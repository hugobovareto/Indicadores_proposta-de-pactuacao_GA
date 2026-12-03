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
# Ensino Médio Estadual
df_ideb = pd.DataFrame([
    {'Ano': 2025, 'Ideb': 3.9, 'Aprendizado': 4.17, 'Fluxo': 0.94},
    {'Ano': 2023, 'Ideb': 3.2, 'Aprendizado': 4.11, 'Fluxo': 0.77},
    {'Ano': 2021, 'Ideb': 2.8, 'Aprendizado': 4.09, 'Fluxo': 0.69},
])

# Gráfico
# Ordena cronologicamente (2021 -> 2023 -> 2026)
df_plot = df_ideb.sort_values('Ano').reset_index(drop=True)

x = np.arange(len(df_plot))
largura = 0.25

cores = {
    'Ideb': '#00a6dc',
    'Aprendizado': '#cc8a42',
    'Fluxo': '#58a75b',
}

fig, ax = plt.subplots(figsize=(9, 5.5))

barras_ideb = ax.bar(x - largura, df_plot['Ideb'], width=largura, label='Ideb', color=cores['Ideb'])
barras_apren = ax.bar(x, df_plot['Aprendizado'], width=largura, label='Aprendizado', color=cores['Aprendizado'])
barras_fluxo = ax.bar(x + largura, df_plot['Fluxo'], width=largura, label='Fluxo', color=cores['Fluxo'])

# Rótulos de dados no topo de cada barra
for barras, fmt in [(barras_ideb, '%.1f'), (barras_apren, '%.2f'), (barras_fluxo, '%.2f')]:
    ax.bar_label(barras, fmt=fmt, padding=3, fontsize=9.5, fontweight='bold', color='#333333')

# Ajusta margem superior para os rótulos não encostarem no topo
valor_max = df_plot[['Ideb', 'Aprendizado', 'Fluxo']].max().max()
ax.set_ylim(0, valor_max * 1.18 if valor_max > 0 else 10)

ax.set_xticks(x)
ax.set_xticklabels(df_plot['Ano'].astype(str), fontsize=11, fontweight='bold')
ax.set_title('Evolução do Ideb, Aprendizado e Fluxo', fontsize=13, fontweight='bold', pad=28)
ax.set_ylabel('Índice / Nota', fontsize=11)

ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.08), ncol=3, frameon=False, fontsize=10.5)
ax.yaxis.grid(True, linestyle='--', alpha=0.35)
ax.set_axisbelow(True)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()


# Gráficos individuais para Ideb, Aprendizado e Fluxo
# Ordena cronologicamente (2021 -> 2023 -> 2026)
df_plot = df_ideb.sort_values('Ano').reset_index(drop=True)
anos = df_plot['Ano'].astype(str)

config_graficos = [
    {'coluna': 'Ideb',        'titulo': 'Evolução do Ideb',        'cor': '#00a6dc', 'decimais': 1, 'ymax': 5},
    {'coluna': 'Aprendizado', 'titulo': 'Evolução do Aprendizado', 'cor': '#cc8a42', 'decimais': 2, 'ymax': 5},
    {'coluna': 'Fluxo',       'titulo': 'Evolução do Fluxo',       'cor': '#58a75b', 'decimais': 2, 'ymax': 1.15},
]

for cfg in config_graficos:
    col = cfg['coluna']
    dec = cfg['decimais']
    valores = df_plot[col]

    fig, ax = plt.subplots(figsize=(7, 4.8))

    barras = ax.bar(anos, valores, color=cfg['cor'], width=0.5)

    # Rótulos com vírgula decimal no topo de cada barra
    rotulos = [f'{v:.{dec}f}'.replace('.', ',') for v in valores]
    ax.bar_label(
        barras,
        labels=rotulos,
        padding=4,
        fontsize=11,
        fontweight='bold',
        color='#333333'
    )

    # Mantém a escala padrão (0-10 para Ideb/Aprendizado e 0-1 para Fluxo) com folga para o rótulo
    teto = max(cfg['ymax'], valores.max() * 1.18) if valores.max() > 0 else cfg['ymax']
    ax.set_ylim(0, teto)

    ax.set_title(cfg['titulo'], fontsize=13, fontweight='bold', pad=14)
    ax.set_ylabel(col, fontsize=11)
    ax.tick_params(axis='x', labelsize=11)

    ax.yaxis.grid(True, linestyle='--', alpha=0.35)
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    # Descomente abaixo para salvar cada arquivo individualmente:
    # plt.savefig(f'grafico_{col.lower()}.png', dpi=300, bbox_inches='tight')
    plt.show()


# Taxas de Rendimento: Abandono, Aprovações e Reprovações (2023, 2024 e 2025)
# Ensino Médio Estadual
df_tx_rendimento = pd.DataFrame([
    {'Ano': 2025, 'Abandono': 3.6, 'Reprovação': 3.0, 'Aprovação': 93.4},
    {'Ano': 2024, 'Abandono': 8.6, 'Reprovação': 13.8, 'Aprovação': 77.6},
    {'Ano': 2023, 'Abandono': 10.2, 'Reprovação': 14.0, 'Aprovação': 75.8},
])

# Gráfico para os 3 indicadores: Abandono, Reprovação e Aprovação
# Ordena cronologicamente (2023 -> 2024 -> 2025)
df_plot = df_tx_rendimento.sort_values('Ano').reset_index(drop=True)
anos = df_plot['Ano'].astype(str)

series_cfg = [
    {'coluna': 'Aprovação',  'cor': '#58a75b'},
    {'coluna': 'Reprovação', 'cor': '#cc8a42'},
    {'coluna': 'Abandono',   'cor': '#d9534f'},
]

fig, ax = plt.subplots(figsize=(9, 5.5))

for s in series_cfg:
    col = s['coluna']
    ax.plot(
        anos,
        df_plot[col],
        marker='o',
        linewidth=2.5,
        markersize=7,
        label=col,
        color=s['cor']
    )

# Rótulos de dados com deslocamento dinâmico para evitar sobreposição entre Reprovação e Abandono
for i, row in df_plot.iterrows():
    # Aprovação sempre acima do ponto
    ax.annotate(
        f"{row['Aprovação']:.1f}%".replace('.', ','),
        xy=(i, row['Aprovação']),
        xytext=(0, 8),
        textcoords='offset points',
        ha='center',
        fontsize=9.5,
        fontweight='bold',
        color='#58a75b'
    )

    # Entre Reprovação e Abandono, quem estiver mais alto fica acima da linha e o menor fica abaixo
    if row['Reprovação'] >= row['Abandono']:
        off_rep, off_aba = 8, -14
    else:
        off_rep, off_aba = -14, 8

    ax.annotate(
        f"{row['Reprovação']:.1f}%".replace('.', ','),
        xy=(i, row['Reprovação']),
        xytext=(0, off_rep),
        textcoords='offset points',
        ha='center',
        fontsize=9.5,
        fontweight='bold',
        color='#cc8a42'
    )
    ax.annotate(
        f"{row['Abandono']:.1f}%".replace('.', ','),
        xy=(i, row['Abandono']),
        xytext=(0, off_aba),
        textcoords='offset points',
        ha='center',
        fontsize=9.5,
        fontweight='bold',
        color='#d9534f'
    )

ax.set_ylim(0, 108)
ax.margins(x=0.12)
ax.set_title('Taxa de Rendimento Escolar (2023–2025)', fontsize=13, fontweight='bold', pad=28)
ax.set_ylabel('Percentual (%)', fontsize=11)
ax.tick_params(axis='x', labelsize=11)

ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.08), ncol=3, frameon=False, fontsize=10.5)
ax.yaxis.grid(True, linestyle='--', alpha=0.35)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
# plt.savefig('grafico_tx_rendimento_geral.png', dpi=300, bbox_inches='tight')
plt.show()


# Um gráfico para cada indicador: Aprovações, Reprovações e Abandono
config_individuais = [
    {'coluna': 'Aprovação',  'titulo': 'Taxa de Aprovação (%)',  'cor': '#58a75b', 'ymax': 105},
    {'coluna': 'Reprovação', 'titulo': 'Taxa de Reprovação (%)', 'cor': '#cc8a42', 'ymax': None},
    {'coluna': 'Abandono',   'titulo': 'Taxa de Abandono (%)',   'cor': '#d9534f', 'ymax': None},
]

for cfg in config_individuais:
    col = cfg['coluna']
    valores = df_plot[col]

    fig, ax = plt.subplots(figsize=(7, 4.5))

    ax.plot(
        anos,
        valores,
        marker='o',
        linewidth=2.5,
        markersize=8,
        color=cfg['cor']
    )

    for i, val in enumerate(valores):
        ax.annotate(
            f'{val:.1f}%'.replace('.', ','),
            xy=(i, val),
            xytext=(0, 9),
            textcoords='offset points',
            ha='center',
            fontsize=10.5,
            fontweight='bold',
            color='#333333'
        )

    teto = cfg['ymax'] if cfg['ymax'] is not None else valores.max() * 1.25
    ax.set_ylim(0, teto)
    ax.margins(x=0.15)

    ax.set_title(cfg['titulo'], fontsize=13, fontweight='bold', pad=14)
    ax.set_ylabel('Percentual (%)', fontsize=11)
    ax.tick_params(axis='x', labelsize=11)

    ax.yaxis.grid(True, linestyle='--', alpha=0.35)
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    # nome_arquivo = col.lower().replace('ç', 'c').replace('ã', 'a')
    # plt.savefig(f'grafico_{nome_arquivo}.png', dpi=300, bbox_inches='tight')
    plt.show()


# Risco de Abandono
# Informações do termômetro
# Só estudantes do EM
df_termometro_em = (
    df_termometro[
        df_termometro['ETAPA_RESUMIDA'].astype('string').str.strip() == 'Ensino Médio'
    ]
    .copy()
)

# Usar o conceito de 'Risco de Abandono' da coluna 'TERMOMETRO_FREQUENCIA'
total_estudantes = len(df_termometro_em)

# 2. Percentual com TERMOMETRO_FREQUENCIA == 'Risco de abandono'
qtd_risco_freq = (
    df_termometro_em['TERMOMETRO_FREQUENCIA']
    .astype('string')
    .str.strip()
    .eq('Risco de abandono')
    .sum()
)
perc_risco_freq = (qtd_risco_freq / total_estudantes) * 100

perc_risco_freq

# Risco de Reprovação
# Usar o conceito de 'Alto Risco' da coluna 'TERMOMETRO_RENDIMENTO'
# 3. Percentual com TERMOMETRO_RENDIMENTO == 'Alto Risco'
qtd_alto_risco_rend = (
    df_termometro_em['TERMOMETRO_RENDIMENTO']
    .astype('string')
    .str.strip()
    .eq('Alto Risco')
    .sum()
)
perc_alto_risco_rend = (qtd_alto_risco_rend / total_estudantes) * 100

perc_alto_risco_rend

# Estudante com ao menos 1 componentes abaixo da média
# Quantidade de linhas com coluna 'Reprovacoes' > 0
qtd_estudantes_reprovacoes = (df_termometro_em['Reprovacoes'] > 0).sum()
perc_estudantes_reprovacoes = (qtd_estudantes_reprovacoes / total_estudantes) * 100

perc_estudantes_reprovacoes


# Média de Frequência dos estudantes
df_termometro_em['% FREQUÊNCIA'].mean()


# Média de frequência por DIREC
# Calcula a média de frequência por DIREC e ordena numericamente (1ª a 16ª)
df_plot = (
    df_termometro_em
    .dropna(subset=['DIREC'])
    .groupby('DIREC', as_index=False)['% FREQUÊNCIA']
    .mean()
    .sort_values(
        by='DIREC',
        key=lambda col: col.astype(str).str.extract(r'(\d+)')[0].astype(float)
    )
    .reset_index(drop=True)
)

fig, ax = plt.subplots(figsize=(12, 5.5))

barras = ax.bar(
    df_plot['DIREC'],
    df_plot['% FREQUÊNCIA'],
    color='#1f77b4',
    width=0.6
)

# Rótulos percentuais no topo de cada barra
rotulos = [f"{v:.1f}%".replace('.', ',') for v in df_plot['% FREQUÊNCIA']]
ax.bar_label(
    barras,
    labels=rotulos,
    padding=4,
    fontsize=9,
    fontweight='bold',
    color='#333333'
)

ax.set_ylim(0, 108)
ax.set_title('Média de Frequência (%) por DIREC — Ensino Médio', fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('DIREC', fontsize=11)
ax.set_ylabel('Frequência Média (%)', fontsize=11)

ax.yaxis.grid(True, linestyle='--', alpha=0.35)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.xticks(rotation=35, ha='right')
plt.tight_layout()
# plt.savefig('grafico_media_frequencia_direc.png', dpi=300, bbox_inches='tight')
plt.show()


# Proficiência por nível
# Não tenho os dados


# Habilidades em defasagem de acordo com as avaliações diagnósticas de 2026
# Não tenho os dados

# Equidade: INSE
# Não tem dados de rendimento, então não tem como fazer recortes por INSE


# Equidade: PPI
# Não tenho os dados


# % INSE baixo
df_inse = pd.DataFrame([
    {'Ano': 2023, 'Media_Inse': 4.5, 'Pc_nivel_1': 2.87, 'Pc_nivel_2': 23.99, 'Pc_nivel_3': 24.37, 'Pc_nivel_4': 22.65, 'Pc_nivel_5': 15.16, 'Pc_nivel_6': 7.3, 'Pc_nivel_7': 3.36, 'Pc_nivel_8': 0.32},
    {'Ano': 2021, 'Media_Inse': 4.57, 'Pc_nivel_1': 2.12, 'Pc_nivel_2': 20.65, 'Pc_nivel_3': 24.48, 'Pc_nivel_4': 24.62, 'Pc_nivel_5': 16.62, 'Pc_nivel_6': 8.02, 'Pc_nivel_7': 3.24, 'Pc_nivel_8': 0.24},
    {'Ano': 2019, 'Media_Inse': 4.43, 'Pc_nivel_1': 3.71, 'Pc_nivel_2': 27.41, 'Pc_nivel_3': 23.11, 'Pc_nivel_4': 21.4, 'Pc_nivel_5': 14.53, 'Pc_nivel_6': 6.65, 'Pc_nivel_7': 2.91, 'Pc_nivel_8': 0.27},
])


# Ordena cronologicamente (2019 -> 2021 -> 2023)
df_plot = df_inse.sort_values('Ano').reset_index(drop=True)
anos = df_plot['Ano'].astype(str)

fig, ax = plt.subplots(figsize=(7, 4.8))

barras = ax.bar(anos, df_plot['Media_Inse'], color='#00a6dc', width=0.5)

# Rótulos com duas casas decimais e vírgula no topo de cada barra
rotulos = [f"{v:.2f}".replace('.', ',') for v in df_plot['Media_Inse']]
ax.bar_label(
    barras,
    labels=rotulos,
    padding=4,
    fontsize=11,
    fontweight='bold',
    color='#333333'
)

ax.set_ylim(0, df_plot['Media_Inse'].max() * 1.25)
ax.set_title('Evolução do INSE Médio por Ano', fontsize=13, fontweight='bold', pad=14)
ax.set_xlabel('Ano', fontsize=11)
ax.set_ylabel('INSE Médio', fontsize=11)
ax.tick_params(axis='x', labelsize=11)

ax.yaxis.grid(True, linestyle='--', alpha=0.35)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
# plt.savefig('grafico_inse_medio.png', dpi=300, bbox_inches='tight')
plt.show()


# Níveis de Inse por ano (2019, 2021 e 2023) - Gráfico de barras empilhadas
# Ordena cronologicamente (2019 -> 2021 -> 2023)
df_plot = df_inse.sort_values('Ano').reset_index(drop=True)
anos = df_plot['Ano'].astype(str)

niveis = [f'Pc_nivel_{i}' for i in range(1, 9)]
rotulos_niveis = [f'Nível {i}' for i in range(1, 9)]

# Paleta sequencial (do Nível 1 ao Nível 8) e cor de texto contrastante para cada faixa
cores = [
    '#d9534f',  # Nível 1
    '#e67e22',  # Nível 2
    '#f1c40f',  # Nível 3
    '#9acd32',  # Nível 4
    '#58a75b',  # Nível 5
    '#17a2b8',  # Nível 6
    '#00a6dc',  # Nível 7
    '#1b4f72',  # Nível 8
]
cores_texto = ['white', 'white', '#222222', '#222222', 'white', 'white', 'white', 'white']

fig, ax = plt.subplots(figsize=(9, 6))

base = np.zeros(len(df_plot))

for col, nome_nivel, cor, cor_txt in zip(niveis, rotulos_niveis, cores, cores_texto):
    valores = df_plot[col].values
    ax.bar(
        anos,
        valores,
        bottom=base,
        width=0.5,
        label=nome_nivel,
        color=cor,
        edgecolor='white',
        linewidth=0.8
    )

    # Exibe o percentual dentro da fatia apenas quando há altura suficiente (>= 4%) para não sobrepor
    for idx, val in enumerate(valores):
        if val >= 4.0:
            ax.annotate(
                f'{val:.1f}%'.replace('.', ','),
                xy=(idx, base[idx] + val / 2),
                ha='center',
                va='center',
                fontsize=9,
                fontweight='bold',
                color=cor_txt
            )

    base += valores

ax.set_ylim(0, 105)
ax.set_title('Distribuição Percentual dos Estudantes por Nível do INSE', fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Ano', fontsize=11)
ax.set_ylabel('Percentual de Estudantes (%)', fontsize=11)
ax.tick_params(axis='x', labelsize=11)

# Inverte a legenda para espelhar a ordem visual do empilhamento (Nível 8 no topo)
handles, labels = ax.get_legend_handles_labels()
ax.legend(
    handles[::-1],
    labels[::-1],
    title='Nível INSE',
    bbox_to_anchor=(1.02, 0.5),
    loc='center left',
    frameon=False,
    fontsize=10
)

ax.yaxis.grid(True, linestyle='--', alpha=0.35)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
# plt.savefig('grafico_inse_niveis_empilhado.png', dpi=300, bbox_inches='tight')
plt.show()














































