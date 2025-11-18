# Variáveis booleanas:
# T = Interesse em Tecnologia
# A = Aptidão Analítica
# C = Criatividade
# P = Afinidade com Pessoas

def ciencia_dados(T, A):
    return T and A    # CD = T · A

def frontend(T, C):
    return T and C    # FE = T · C

def gestao_projetos(A, P):
    return A and P    # GP = A · P

def design_digital(C, A):
    return C and (not A)   # DD = C · ¬A

# Mapas de Karnaugh

def imprimir_karnaugh_ciencia_dados():
    print("""
Mapa de Karnaugh – Ciência de Dados (CD)

        A
        0   1
T  0 |  0   0
   1 |  0   1

Simplificação: CD = T · A
""")


def imprimir_karnaugh_frontend():
    print("""
Mapa de Karnaugh – Frontend (FE)

        C
        0   1
T  0 |  0   0
   1 |  0   1

Simplificação: FE = T · C
""")


def imprimir_karnaugh_gestao_projetos():
    print("""
Mapa de Karnaugh – Gestão de Projetos (GP)

        P
        0   1
A  0 |  0   0
   1 |  0   1

Simplificação: GP = A · P
""")


def imprimir_karnaugh_design_digital():
    print("""
Mapa de Karnaugh – Design Digital (DD)

        A
        0   1
C  0 |  0   0
   1 |  1   0

Simplificação: DD = C · ¬A
""")


def imprimir_karnaugh():
    print("""
[1] Ciência de Dados
[2] Frontend
[3] Gestão de Projetos
[4] Design Digital
""")

    opc = input("Escolha o mapa que deseja visualizar: ")

    if opc == "1":
        imprimir_karnaugh_ciencia_dados()
    elif opc == "2":
        imprimir_karnaugh_frontend()
    elif opc == "3":
        imprimir_karnaugh_gestao_projetos()
    elif opc == "4":
        imprimir_karnaugh_design_digital()
    else:
        print("Opção inválida.")


def imprimir_funcoes_booleanas():
    print("""
Expressões Booleanas (após simplificação):

- Ciência de Dados:      CD = T · A
- Frontend:              FE = T · C
- Gestão de Projetos:    GP = A · P
- Design Digital:        DD = C · ¬A
""")


def imprimir_menu():
    print("\n[1] Ver variáveis (T, A, C, P)")
    print("[2] Fazer orientação profissional")
    print("[3] Ver expressões booleanas")
    print("[4] Ver tabela verdade completa")
    print("[5] Ver mapa de Karnaugh")
    print("[0] Sair")


def imprimir_variaveis():
    print("""
Variáveis do sistema:
T = Interesse em Tecnologia
A = Aptidão Analítica
C = Criatividade
P = Afinidade com Pessoas
""")