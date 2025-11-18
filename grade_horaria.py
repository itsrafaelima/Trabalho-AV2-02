"""
grade_horaria.py

Sistema de Geração Automática de Grade Horária
Curso: Ciência da Computação
Método: Algoritmo Genético

Autor: Trabalho AV2 - Algoritmos Genéticos
Data: 2025
"""

import random
import matplotlib.pyplot as plt
from collections import defaultdict, namedtuple
from typing import List, Dict, Set, Tuple

# ============================================================================
# ESTRUTURAS DE DADOS
# ============================================================================

Disciplina = namedtuple("Disciplina", ["id", "nome", "periodo", "turma", "alunos", "ead", "tempos"])

# Definição completa das disciplinas
DISCIPLINAS = [
    # 1º Período - Turma A
    Disciplina("LFT_1A", "Laboratórios de Fundamentos em TIC", "1", "1A", 50, False, 3),
    Disciplina("RC_1A", "Robótica Computacional", "1", "1A", 50, False, 3),
    Disciplina("RPC_1A", "Resolução de Problemas Computacionais", "1", "1A", 50, False, 3),
    Disciplina("CE_1A", "Comunicação e Expressão", "1", "1A", 50, True, 3),
    
    # 1º Período - Turma B
    Disciplina("LFT_1B", "Laboratórios de Fundamentos em TIC", "1", "1B", 50, False, 3),
    Disciplina("RC_1B", "Robótica Computacional", "1", "1B", 50, False, 3),
    Disciplina("RPC_1B", "Resolução de Problemas Computacionais", "1", "1B", 50, False, 3),
    Disciplina("CE_1B", "Comunicação e Expressão", "1", "1B", 50, True, 3),
    
    # 2º/3º Período - Turma A
    Disciplina("GAAL_23A", "Geometria Analítica e Álgebra Linear", "2/3", "23A", 73, False, 3),
    Disciplina("IFT_23A", "Introdução à Física Teórica e Experimental", "2/3", "23A", 73, False, 3),
    Disciplina("EDP_23A", "Estruturas de Dados e Paradigmas", "2/3", "23A", 73, False, 3),
    Disciplina("CDS_23A", "Cidadania, Diversidade e Sustentabilidade", "2/3", "23A", 73, True, 3),
    
    # 2º/3º Período - Turma B
    Disciplina("GAAL_23B", "Geometria Analítica e Álgebra Linear", "2/3", "23B", 27, False, 3),
    Disciplina("IFT_23B", "Introdução à Física Teórica e Experimental", "2/3", "23B", 27, False, 3),
    Disciplina("EDP_23B", "Estruturas de Dados e Paradigmas", "2/3", "23B", 27, False, 3),
    Disciplina("CDS_23B", "Cidadania, Diversidade e Sustentabilidade", "2/3", "23B", 27, True, 3),
    
    # 4º/5º Período - Turma A
    Disciplina("PE_45A", "Probabilidade e Estatística", "4/5", "45A", 57, False, 3),
    Disciplina("C2_45A", "Cálculo II", "4/5", "45A", 57, False, 3),
    Disciplina("BD_45A", "Banco de Dados", "4/5", "45A", 57, False, 3),
    Disciplina("ES_45A", "Engenharia de Software", "4/5", "45A", 57, False, 3),
    Disciplina("PDWF_45A", "Projeto de Desenvolvimento Web Front-End", "4/5", "45A", 57, False, 3),
    Disciplina("EI_45A", "Empreendedorismo e Inovação", "4/5", "45A", 57, True, 3),
    
    # 4º/5º Período - Turma B
    Disciplina("PE_45B", "Probabilidade e Estatística", "4/5", "45B", 26, False, 3),
    Disciplina("C2_45B", "Cálculo II", "4/5", "45B", 26, False, 3),
    Disciplina("BD_45B", "Banco de Dados", "4/5", "45B", 26, False, 3),
    Disciplina("ES_45B", "Engenharia de Software", "4/5", "45B", 26, False, 3),
    Disciplina("PDWF_45B", "Projeto de Desenvolvimento Web Front-End", "4/5", "45B", 26, False, 3),
    Disciplina("EI_45B", "Empreendedorismo e Inovação", "4/5", "45B", 26, True, 3),
    
    # 6º/7º Período - Turma A
    Disciplina("COMP_67A", "Compiladores", "6/7", "67A", 55, False, 3),
    Disciplina("CGPI_67A", "Computação Gráfica e Processamento de Imagens", "6/7", "67A", 55, False, 3),
    Disciplina("DAM_67A", "Desenvolvimento de Aplicações Móveis", "6/7", "67A", 55, False, 3),
    Disciplina("PDMR_67A", "Projeto de Desenvolvimento Mobile e RA", "6/7", "67A", 55, False, 3),
    Disciplina("TCC1_67A", "TCC 1", "6/7", "67A", 55, False, 3),
    Disciplina("CCG_67A", "Cenários, Cultura e Globalização", "6/7", "67A", 55, True, 3),
    
    # 6º/7º Período - Turma B
    Disciplina("COMP_67B", "Compiladores", "6/7", "67B", 41, False, 3),
    Disciplina("CGPI_67B", "Computação Gráfica e Processamento de Imagens", "6/7", "67B", 41, False, 3),
    Disciplina("DAM_67B", "Desenvolvimento de Aplicações Móveis", "6/7", "67B", 41, False, 3),
    Disciplina("PDMR_67B", "Projeto de Desenvolvimento Mobile e RA", "6/7", "67B", 41, False, 3),
    Disciplina("TCC1_67B", "TCC 1", "6/7", "67B", 41, False, 3),
    Disciplina("CCG_67B", "Cenários, Cultura e Globalização", "6/7", "67B", 41, True, 3),
]

# Mapeamento de siglas para nomes de disciplinas
DISCIPLINAS_MAP = {
    "LFT": "Laboratórios de Fundamentos em TIC",
    "RC": "Robótica Computacional",
    "RPC": "Resolução de Problemas Computacionais",
    "GAAL": "Geometria Analítica e Álgebra Linear",
    "IFT": "Introdução à Física Teórica e Experimental",
    "EDP": "Estruturas de Dados e Paradigmas",
    "PE": "Probabilidade e Estatística",
    "C2": "Cálculo II",
    "BD": "Banco de Dados",
    "ES": "Engenharia de Software",
    "PDWF": "Projeto de Desenvolvimento Web Front-End",
    "COMP": "Compiladores",
    "CGPI": "Computação Gráfica e Processamento de Imagens",
    "DAM": "Desenvolvimento de Aplicações Móveis",
    "PDMR": "Projeto de Desenvolvimento Mobile e RA",
    "TCC1": "TCC 1",
}

# Aderência dos professores (quais disciplinas podem lecionar)
ADERENCIA_PROFESSORES = {
    "Alberto Angonese": ["RC"],
    "Rodrigo Braga": ["LFT", "RPC", "PDWF"],
    "Antonio Pedrosa": ["PDWF", "PDMR"],
    "Chessman Kennedy": ["DAM", "COMP", "BD"],
    "Victor Thomaz": ["LFT", "TCC1"],
    "Hélio de Paula": ["CGPI"],
    "Eugenio Silva": ["COMP", "TCC1"],
    "Danielle Santos": ["PE"],
    "Andre Campos": ["ES"],
    "Rosemberg Brasileiro": ["IFT", "C2"],
    "Alexandra Raibolt": ["EDP"],
    "Leandro Lima": ["GAAL"],
    "Professor Concurso": ["C2", "GAAL"],
    "Professor EAD": ["CE", "CDS", "EI", "CCG"],  # Todas EAD
}

# Disponibilidade dos professores (dias da semana)
# 0=Segunda, 1=Terça, 2=Quarta, 3=Quinta, 4=Sexta, 5=Sábado
DISPONIBILIDADE_PROFESSORES = {
    "Alberto Angonese": {0, 1},  # 2 dias/semana
    "Rodrigo Braga": {0, 1, 2, 3, 4},  # 5 dias/semana
    "Antonio Pedrosa": {0, 2, 4},  # 3 dias/semana
    "Chessman Kennedy": {0, 1, 2, 3, 4},  # 5 dias/semana
    "Victor Thomaz": {1, 2},  # 2 dias (terça online, quarta presencial)
    "Hélio de Paula": {0, 2},  # 2 dias/semana
    "Eugenio Silva": {3, 4},  # 2 dias (quinta presencial, sexta online)
    "Danielle Santos": {0, 2},  # 2 dias (segunda e quarta)
    "Andre Campos": {1, 2, 4},  # 3 dias/semana
    "Rosemberg Brasileiro": {0, 1, 2, 3},  # 4 dias/semana
    "Alexandra Raibolt": {0, 1},  # 2 dias (segunda e terça)
    "Leandro Lima": {3},  # 1 dia (quinta)
    "Professor Concurso": {0, 2, 4},  # 3 dias/semana
    "Professor EAD": {5},  # Sábado
}

# Dias e horários
DIAS_SEMANA = [0, 1, 2, 3, 4]  # Segunda a Sexta
SABADO = 5
HORARIOS = [0, 1, 2]  # 19h, 20h, 21h (3 tempos)
NOMES_DIAS = {0: "Segunda", 1: "Terça", 2: "Quarta", 3: "Quinta", 4: "Sexta", 5: "Sábado"}
NOMES_HORARIOS = {0: "19:00", 1: "20:00", 2: "21:00"}

# ============================================================================
# FUNÇÕES AUXILIARES
# ============================================================================

def obter_professores_possiveis(disc_id: str) -> List[str]:
    """Retorna lista de professores que podem lecionar a disciplina"""
    # Extrair sigla da disciplina (ex: "LFT_1A" -> "LFT")
    sigla = disc_id.split('_')[0]
    
    # Disciplinas EAD
    if sigla in ["CE", "CDS", "EI", "CCG"]:
        return ["Professor EAD"]
    
    # Buscar professores com aderência
    professores = []
    for prof, disciplinas in ADERENCIA_PROFESSORES.items():
        if sigla in disciplinas:
            professores.append(prof)
    
    return professores if professores else ["Professor Concurso"]

# ============================================================================
# REPRESENTAÇÃO GENÉTICA
# ============================================================================

class Gene:
    """Representa uma alocação de disciplina"""
    def __init__(self, disciplina: Disciplina, professor: str, dia: int, horario: int):
        self.disciplina = disciplina
        self.professor = professor
        self.dia = dia
        self.horario = horario
    
    def __repr__(self):
        return f"{self.disciplina.id}|{self.professor}|{NOMES_DIAS[self.dia]}|{NOMES_HORARIOS[self.horario]}"
    
    def copy(self):
        return Gene(self.disciplina, self.professor, self.dia, self.horario)

def criar_gene_aleatorio(disciplina: Disciplina) -> Gene:
    """Cria um gene aleatório respeitando restrições básicas"""
    professores = obter_professores_possiveis(disciplina.id)
    
    if not professores:
        professores = ["Professor Concurso"]
    
    professor = random.choice(professores)
    
    # Se for EAD, alocar no sábado
    if disciplina.ead:
        dia = SABADO
        horario = random.choice(HORARIOS)
    else:
        # Tentar alocar em dia disponível do professor
        dias_prof = DISPONIBILIDADE_PROFESSORES.get(professor, set(DIAS_SEMANA))
        dias_validos = list(dias_prof.intersection(set(DIAS_SEMANA)))
        
        if dias_validos:
            dia = random.choice(dias_validos)
        else:
            dia = random.choice(DIAS_SEMANA)
        
        horario = random.choice(HORARIOS)
    
    return Gene(disciplina, professor, dia, horario)

def criar_cromossomo() -> List[Gene]:
    """Cria um cromossomo (solução completa)"""
    return [criar_gene_aleatorio(disc) for disc in DISCIPLINAS]

# ============================================================================
# FUNÇÃO DE FITNESS
# ============================================================================

def calcular_fitness(cromossomo: List[Gene]) -> float:
    """
    Calcula o fitness do cromossomo.
    Quanto maior o fitness, melhor a solução.
    Penalidades reduzem o fitness.
    """
    penalidade = 0
    
    # Estruturas para detectar conflitos
    prof_horario = defaultdict(list)  # (prof, dia, horario) -> [genes]
    turma_horario = defaultdict(list)  # (turma, dia, horario) -> [genes]
    
    for gene in cromossomo:
        disc = gene.disciplina
        prof = gene.professor
        dia = gene.dia
        horario = gene.horario
        
        # Registrar ocupação
        chave_prof = (prof, dia, horario)
        chave_turma = (disc.turma, dia, horario)
        
        prof_horario[chave_prof].append(gene)
        turma_horario[chave_turma].append(gene)
        
        # PENALIDADE 1: Professor sem aderência à disciplina
        sigla = disc.id.split('_')[0]
        aderencias = ADERENCIA_PROFESSORES.get(prof, [])
        if sigla not in aderencias and prof != "Professor Concurso":
            penalidade += 200
        
        # PENALIDADE 2: Professor fora da disponibilidade
        dias_disponiveis = DISPONIBILIDADE_PROFESSORES.get(prof, set())
        if dia not in dias_disponiveis:
            penalidade += 150
        
        # PENALIDADE 3: Disciplina EAD fora do sábado
        if disc.ead and dia != SABADO:
            penalidade += 300
        
        # PENALIDADE 4: Disciplina não-EAD no sábado
        if not disc.ead and dia == SABADO:
            penalidade += 100
    
    # PENALIDADE 5: Conflitos de professor (mesmo professor, mesmo horário)
    for chave, genes in prof_horario.items():
        if len(genes) > 1:
            penalidade += 500 * (len(genes) - 1)
    
    # PENALIDADE 6: Conflitos de turma (mesma turma, mesmo horário)
    for chave, genes in turma_horario.items():
        if len(genes) > 1:
            penalidade += 500 * (len(genes) - 1)
    
    # Fitness inverso à penalidade
    fitness = 1000.0 / (1.0 + penalidade)
    return fitness

# ============================================================================
# OPERADORES GENÉTICOS
# ============================================================================

def selecao_torneio(populacao: List[List[Gene]], tamanho_torneio: int = 3) -> List[Gene]:
    """Seleção por torneio"""
    competidores = random.sample(populacao, min(tamanho_torneio, len(populacao)))
    competidores.sort(key=calcular_fitness, reverse=True)
    return competidores[0]

def cruzamento_um_ponto(pai: List[Gene], mae: List[Gene]) -> Tuple[List[Gene], List[Gene]]:
    """Cruzamento de um ponto"""
    if len(pai) < 2:
        return [g.copy() for g in pai], [g.copy() for g in mae]
    
    ponto = random.randint(1, len(pai) - 1)
    
    filho1 = [g.copy() for g in pai[:ponto]] + [g.copy() for g in mae[ponto:]]
    filho2 = [g.copy() for g in mae[:ponto]] + [g.copy() for g in pai[ponto:]]
    
    return filho1, filho2

def mutacao(cromossomo: List[Gene], taxa_mutacao: float = 0.1):
    """Aplica mutação no cromossomo"""
    for gene in cromossomo:
        if random.random() < taxa_mutacao:
            # Tipo de mutação aleatória
            tipo_mutacao = random.choice(['professor', 'dia', 'horario', 'completa'])
            
            if tipo_mutacao == 'professor':
                # Mudar professor
                professores = obter_professores_possiveis(gene.disciplina.id)
                if professores:
                    gene.professor = random.choice(professores)
            
            elif tipo_mutacao == 'dia':
                # Mudar dia
                if gene.disciplina.ead:
                    gene.dia = SABADO
                else:
                    dias_prof = DISPONIBILIDADE_PROFESSORES.get(gene.professor, set(DIAS_SEMANA))
                    dias_validos = list(dias_prof.intersection(set(DIAS_SEMANA)))
                    if dias_validos:
                        gene.dia = random.choice(dias_validos)
                    else:
                        gene.dia = random.choice(DIAS_SEMANA)
            
            elif tipo_mutacao == 'horario':
                # Mudar horário
                gene.horario = random.choice(HORARIOS)
            
            else:  # mutação completa
                novo_gene = criar_gene_aleatorio(gene.disciplina)
                gene.professor = novo_gene.professor
                gene.dia = novo_gene.dia
                gene.horario = novo_gene.horario

# ============================================================================
# ALGORITMO GENÉTICO PRINCIPAL
# ============================================================================

def executar_algoritmo_genetico(
    tamanho_populacao: int = 100,
    numero_geracoes: int = 500,
    taxa_mutacao: float = 0.15,
    taxa_elitismo: float = 0.1,
    tamanho_torneio: int = 5,
    seed: int = None,
    verbose: bool = True
) -> Tuple[List[Gene], List[float]]:
    """
    Executa o Algoritmo Genético para geração de grade horária
    
    Retorna:
        melhor_solucao: Melhor cromossomo encontrado
        historico_fitness: Lista com fitness médio de cada geração
    """
    if seed is not None:
        random.seed(seed)
    
    # Inicializar população
    populacao = [criar_cromossomo() for _ in range(tamanho_populacao)]
    
    melhor_solucao = None
    melhor_fitness_global = 0
    historico_fitness = []
    
    num_elites = max(1, int(tamanho_populacao * taxa_elitismo))
    
    for geracao in range(numero_geracoes):
        # Avaliar população
        populacao.sort(key=calcular_fitness, reverse=True)
        
        fitness_atual = calcular_fitness(populacao[0])
        fitness_medio = sum(calcular_fitness(ind) for ind in populacao) / len(populacao)
        historico_fitness.append(fitness_medio)
        
        # Atualizar melhor solução
        if melhor_solucao is None or fitness_atual > melhor_fitness_global:
            melhor_solucao = [g.copy() for g in populacao[0]]
            melhor_fitness_global = fitness_atual
        
        # Exibir progresso
        if verbose and (geracao % 50 == 0 or geracao == numero_geracoes - 1):
            print(f"Geração {geracao:4d} | Fitness Médio: {fitness_medio:.6f} | Melhor: {melhor_fitness_global:.6f}")
        
        # Criar nova população
        nova_populacao = []
        
        # Elitismo: manter os melhores
        for i in range(num_elites):
            nova_populacao.append([g.copy() for g in populacao[i]])
        
        # Gerar novos indivíduos
        while len(nova_populacao) < tamanho_populacao:
            pai = selecao_torneio(populacao, tamanho_torneio)
            mae = selecao_torneio(populacao, tamanho_torneio)
            
            filho1, filho2 = cruzamento_um_ponto(pai, mae)
            
            mutacao(filho1, taxa_mutacao)
            mutacao(filho2, taxa_mutacao)
            
            nova_populacao.append(filho1)
            if len(nova_populacao) < tamanho_populacao:
                nova_populacao.append(filho2)
        
        populacao = nova_populacao
    
    return melhor_solucao, historico_fitness

# ============================================================================
# ANÁLISE E VISUALIZAÇÃO
# ============================================================================

def analisar_solucao(solucao: List[Gene]):
    """Analisa e exibe estatísticas da solução"""
    print("\n" + "="*80)
    print("ANÁLISE DA SOLUÇÃO")
    print("="*80)
    
    fitness = calcular_fitness(solucao)
    print(f"\nFitness Final: {fitness:.6f}")
    
    # Conflitos
    conflitos_prof = 0
    conflitos_turma = 0
    prof_horario = defaultdict(list)
    turma_horario = defaultdict(list)
    
    violacoes_aderencia = 0
    violacoes_disponibilidade = 0
    ead_fora_sabado = 0
    nao_ead_no_sabado = 0
    
    for gene in solucao:
        chave_prof = (gene.professor, gene.dia, gene.horario)
        chave_turma = (gene.disciplina.turma, gene.dia, gene.horario)
        
        prof_horario[chave_prof].append(gene)
        turma_horario[chave_turma].append(gene)
        
        # Verificar violações
        sigla = gene.disciplina.id.split('_')[0]
        aderencias = ADERENCIA_PROFESSORES.get(gene.professor, [])
        if sigla not in aderencias and gene.professor != "Professor Concurso":
            violacoes_aderencia += 1
        
        dias_disponiveis = DISPONIBILIDADE_PROFESSORES.get(gene.professor, set())
        if gene.dia not in dias_disponiveis:
            violacoes_disponibilidade += 1
        
        if gene.disciplina.ead and gene.dia != SABADO:
            ead_fora_sabado += 1
        
        if not gene.disciplina.ead and gene.dia == SABADO:
            nao_ead_no_sabado += 1
    
    for genes in prof_horario.values():
        if len(genes) > 1:
            conflitos_prof += len(genes) - 1
    
    for genes in turma_horario.values():
        if len(genes) > 1:
            conflitos_turma += len(genes) - 1
    
    print(f"\nRestrições Violadas:")
    print(f"  - Conflitos de Professor: {conflitos_prof}")
    print(f"  - Conflitos de Turma: {conflitos_turma}")
    print(f"  - Violações de Aderência: {violacoes_aderencia}")
    print(f"  - Violações de Disponibilidade: {violacoes_disponibilidade}")
    print(f"  - Disciplinas EAD fora do Sábado: {ead_fora_sabado}")
    print(f"  - Disciplinas não-EAD no Sábado: {nao_ead_no_sabado}")
    
    total_violacoes = (conflitos_prof + conflitos_turma + violacoes_aderencia + 
                       violacoes_disponibilidade + ead_fora_sabado + nao_ead_no_sabado)
    
    print(f"\nTotal de Violações: {total_violacoes}")
    
    if total_violacoes == 0:
        print("\n✓ SOLUÇÃO VIÁVEL ENCONTRADA! Todas as restrições foram satisfeitas.")
    else:
        print("\n✗ Solução com violações. Considere aumentar o número de gerações.")

def imprimir_grade_horaria(solucao: List[Gene]):
    """Imprime a grade horária de forma organizada"""
    print("\n" + "="*80)
    print("GRADE HORÁRIA GERADA")
    print("="*80)
    
    # Organizar por turma
    turmas = {}
    for gene in solucao:
        turma = gene.disciplina.turma
        if turma not in turmas:
            turmas[turma] = []
        turmas[turma].append(gene)
    
    for turma in sorted(turmas.keys()):
        print(f"\n{'─'*80}")
        print(f"TURMA {turma}")
        print(f"{'─'*80}")
        
        genes_turma = sorted(turmas[turma], key=lambda g: (g.dia, g.horario))
        
        for gene in genes_turma:
            disc_nome = gene.disciplina.nome
            prof = gene.professor
            dia = NOMES_DIAS[gene.dia]
            hora = NOMES_HORARIOS[gene.horario]
            ead = " (EAD)" if gene.disciplina.ead else ""
            
            print(f"  {disc_nome:50s} | {prof:20s} | {dia:10s} {hora}{ead}")

def plotar_evolucao_fitness(historico: List[float]):
    """Plota gráfico da evolução do fitness"""
    plt.figure(figsize=(12, 6))
    plt.plot(historico, linewidth=2, color='#2E86AB')
    plt.xlabel('Geração', fontsize=12)
    plt.ylabel('Fitness Médio', fontsize=12)
    plt.title('Evolução do Fitness ao Longo das Gerações', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('evolucao_fitness.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("\nGráfico salvo como 'evolucao_fitness.png'")

# ============================================================================
# EXECUÇÃO PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    print("="*80)
    print("SISTEMA DE GERAÇÃO AUTOMÁTICA DE GRADE HORÁRIA")
    print("Curso: Ciência da Computação")
    print("Método: Algoritmo Genético")
    print("="*80)
    
    # Parâmetros do AG
    PARAMETROS = {
        'tamanho_populacao': 150,
        'numero_geracoes': 1000,
        'taxa_mutacao': 0.15,
        'taxa_elitismo': 0.10,
        'tamanho_torneio': 5,
        'seed': 42,
        'verbose': True
    }
    
    print("\nParâmetros do Algoritmo Genético:")
    for param, valor in PARAMETROS.items():
        print(f"  {param}: {valor}")
    
    print("\nIniciando execução...\n")
    
    # Executar AG
    melhor_solucao, historico = executar_algoritmo_genetico(**PARAMETROS)
    
    # Análise dos resultados
    analisar_solucao(melhor_solucao)
    
    # Exibir grade horária
    imprimir_grade_horaria(melhor_solucao)
    
    # Plotar evolução
    plotar_evolucao_fitness(historico)
    
    print("\n" + "="*80)
    print("EXECUÇÃO CONCLUÍDA")
    print("="*80)