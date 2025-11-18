from logica import imprimir_menu, imprimir_funcoes_booleanas, imprimir_variaveis, imprimir_karnaugh
from tabela_verdade import gerar_tabela_verdade
from regras import orientar_profissao

def main():

    while True:
        imprimir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            imprimir_variaveis()


        elif opcao == "2":

            print("\nDigite 0 ou 1 para cada variável:")

            def ler_entrada(msg):

                while True:
                    valor = input(msg).strip()
                    if valor in ("0", "1"):
                        return int(valor)
                    else:
                        print("Entrada inválida! Digite apenas 0 ou 1.\n")

            T = ler_entrada("Interesse em Tecnologia (T): ")
            A = ler_entrada("Aptidão Analítica (A): ")
            C = ler_entrada("Criatividade (C): ")
            P = ler_entrada("Afinidade com Pessoas (P): ")

            resultado = orientar_profissao(T, A, C, P)

            print("\nCarreiras recomendadas:")

            for i in resultado:
                print("-", i)

        elif opcao == "3":
            imprimir_funcoes_booleanas()

        elif opcao == "4":
            gerar_tabela_verdade()

        elif opcao == "5":
            imprimir_karnaugh()

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
