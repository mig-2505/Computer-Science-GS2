from logica import ciencia_dados, frontend, gestao_projetos, design_digital

def gerar_tabela_verdade():
    print("\nT A C P | CD FE GP DD")
    print("----------------------")

    for T in [0, 1]:
        for A in [0, 1]:
            for C in [0, 1]:
                for P in [0, 1]:

                    CD = ciencia_dados(T, A)
                    FE = frontend(T, C)
                    GP = gestao_projetos(A, P)
                    DD = design_digital(C, A)

                    print(f"{T} {A} {C} {P} |  {int(CD)}  {int(FE)}  {int(GP)}  {int(DD)}")
