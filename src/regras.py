from logica import ciencia_dados, frontend, gestao_projetos, design_digital

def orientar_profissao(T, A, C, P):
    recomendacoes = []

    if ciencia_dados(T, A):
        recomendacoes.append("Ciência de Dados")

    if frontend(T, C):
        recomendacoes.append("Desenvolvimento Frontend")

    if gestao_projetos(A, P):
        recomendacoes.append("Gestão de Projetos")

    if design_digital(C, A):
        recomendacoes.append("Design Digital")

    if not recomendacoes:
        recomendacoes.append("Nenhuma carreira se encaixa no perfil.")

    return recomendacoes
