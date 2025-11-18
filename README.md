# Sistema Lógico de Orientação Profissional (GS2)

## Descrição do Projeto

Este projeto consiste em um **Sistema Lógico de Recomendação de Carreiras** desenvolvido em Python. O objetivo é simular a tomada de decisão para orientar profissionais para carreiras do futuro, utilizando fundamentos de **Lógica Booleana**, **Tabela Verdade** e **Mapas de Karnaugh**.

O sistema analisa 4 competências fundamentais (variáveis booleanas) e, através de circuitos lógicos simulados via software, determina qual profissão é a mais adequada para o perfil do usuário.

---

## Lógica do Sistema

O sistema baseia-se em 4 variáveis de entrada:

**T** = Interesse em **Tecnologia** 

**A** = Aptidão **Analítica** 

**C** = **Criatividade** 

**P** = Afinidade com **Pessoas** 

### Expressões Booleanas e Saídas

As carreiras sugeridas são calculadas com base nas seguintes simplificações lógicas (obtidas via Mapa de Karnaugh):

1.  **Ciência de Dados (CD):** Requer Tecnologia e perfil Analítico.
    * $$CD = T \cdot A$$
2.  **Frontend (FE):** Requer Tecnologia e Criatividade.
    * $$FE = T \cdot C$$
3.  **Gestão de Projetos (GP):** Requer perfil Analítico e afinidade com Pessoas.
    * $$GP = A \cdot P$$
4.  **Design Digital (DD):** Requer Criatividade, mas foco menos analítico (foco visual/artístico).
    * $$DD = C \cdot \neg A$$

## Funcionalidades
Ao executar o sistema, o usuário tem acesso a um menu interativo com as seguintes opções:

1. **Ver Variáveis**: Explica o significado de T, A, C, P.
2. **Fazer Orientação Profissional**: O usuário insere 1 (Sim) ou 0 (Não) para cada competência e o sistema retorna as carreiras compatíveis.
3. **Ver Expressões Booleanas**: Exibe as fórmulas matemáticas usadas no cálculo.
4. **Ver Tabela Verdade Completa**: Gera automaticamente todas as 16 possibilidades de perfis e seus resultados.
5. **Ver Mapas de Karnaugh**: Visualização em texto dos mapas de simplificação para cada carreira.

## Como Rodar o Projeto
1. Clone o repositório:
```
git clone [https://github.com/mig-2505/Computer-Science-GS2.git](https://github.com/mig-2505/Computer-Science-GS2.git)
cd Computer-Science-GS2
```

2. Execute a aplicação:
```
python src/app.py
```

## Exemplo de uso:
```
Escolha uma opção: 2

Digite 0 ou 1 para cada variável:
Interesse em Tecnologia (T): 1
Aptidão Analítica (A): 1
Criatividade (C): 0
Afinidade com Pessoas (P): 0

Carreiras recomendadas:
- Ciência de Dados
```

## Integrantes
1. Miguel Vanucci RM: 563491
2. Igor Zuvela RM: 563602
