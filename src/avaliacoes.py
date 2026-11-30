DIA_1 = [
    {
        "aluno": "Ana Souza",
        "pergunta": "O que é uma variável em programação?",
        "resposta": "Variavel é tipo uma caixinha onde o computador guarda um valor, "
                    "tipo um número ou uma palavra. Dá pra mudar o valor depois, "
                    "por isso chama variável.",
        "usou_ia": False,
        "detector": 18,
        "evidencia": "O histórico do documento mostra digitação gradual durante "
                     "12 minutos, com várias correções.",
        "explicacao": "O texto informal, com marcas de escrita humana, era autêntico.",
    },
    {
        "aluno": "Bruno Lima",
        "pergunta": "Explique o que é fotossíntese.",
        "resposta": "A fotossíntese é um processo bioquímico multifacetado, fundamental "
                    "para a manutenção da vida no planeta. Em suma, trata-se da conversão "
                    "de energia luminosa em energia química, de forma eficiente e sustentável.",
        "usou_ia": True,
        "detector": 93,
        "evidencia": "O histórico mostra que o texto inteiro foi colado de uma só vez, "
                     "em 5 segundos. Bruno também não soube explicar a palavra 'bioquímico'.",
        "explicacao": "O texto foi gerado por IA e colado. Investigar era a decisão correta.",
    },
    {
        "aluno": "Carla Mendes",
        "pergunta": "Qual foi a causa principal da Revolução Francesa?",
        "resposta": "Segundo o que estudamos, a crise financeira do Estado e a desigualdade "
                    "entre os três estados foram as principais causas. A população mais pobre "
                    "pagava muitos impostos, enquanto a nobreza e o clero tinham privilégios.",
        "usou_ia": False,
        "detector": 88,
        "evidencia": "Nas provas anteriores, Carla já escrevia com o mesmo estilo "
                     "organizado. O histórico mostra digitação contínua por 20 minutos.",
        "explicacao": "FALSO POSITIVO: escrever bem e de forma organizada não é prova "
                      "de uso de IA. O detector errou.",
    },
    {
        "aluno": "Diego Alves",
        "pergunta": "Para que serve um laço de repetição (for)?",
        "resposta": "O laço for permite repetir um bloco de código várias vezes. "
                    "Segundo Silva (2019) em 'Algoritmos Modernos', ele reduz erros "
                    "e melhora a eficiência do código.",
        "usou_ia": True,
        "detector": 22,
        "evidencia": "O livro 'Algoritmos Modernos' de Silva (2019) não existe. "
                     "Diego não soube explicar de onde tirou a citação.",
        "explicacao": "FALSO NEGATIVO: o detector não percebeu, mas a citação inventada "
                      "(um erro típico de IA) entregou o problema.",
    },
    {
        "aluno": "Elisa Rocha",
        "pergunta": "Cite dois estados da matéria.",
        "resposta": "Os estados da matéria são sólido e líquido. Gasoso tbm mas aí "
                    "seria 3, eu esqueci de contar kk",
        "usou_ia": False,
        "detector": 45,
        "evidencia": "A resposta foi escrita em sala, com tempo cronometrado.",
        "explicacao": "Resposta com erros e informalidade: claramente escrita por um humano.",
    },
]

DIA_2 = [
    {
        "aluno": "Felipe Costa",
        "pergunta": "O que é um algoritmo?",
        "resposta": "Algoritmo é uma sequencia de passos pra resolver um problema. "
                    "Tipo uma receita de bolo, que tem ordem e cada passo precisa ser claro.",
        "usou_ia": False,
        "detector": 62,
        "evidencia": "Felipe usou a mesma analogia da receita de bolo em aula, na semana "
                     "passada. O histórico mostra digitação gradual.",
        "explicacao": "O detector mostrou suspeita média, mas o aluno escreveu por conta própria.",
    },
    {
        "aluno": "Gabriela Nunes",
        "pergunta": "Explique a diferença entre clima e tempo.",
        "resposta": "Tempo refere-se às condições atmosféricas em um momento específico, "
                    "enquanto clima representa o padrão médio observado ao longo de décadas. "
                    "Ambos são conceitos distintos, porém complementares.",
        "usou_ia": True,
        "detector": 48,
        "evidencia": "O histórico mostra o texto colado de uma só vez. Quando perguntada "
                     "oralmente, Gabriela não soube repetir a explicação.",
        "explicacao": "O detector ficou em dúvida, mas as evidências mostram uso de IA.",
    },
    {
        "aluno": "Hugo Pires",
        "pergunta": "Por que a água do mar é salgada?",
        "resposta": "A água do mar é salgada porque os rios levam sais minerais das rochas "
                    "até o oceano. Com a evaporação da água, o sal fica e se acumula ao "
                    "longo de milhões de anos.",
        "usou_ia": False,
        "detector": 91,
        "evidencia": "Hugo é monitor de ciências. O histórico mostra digitação contínua "
                     "e ele explicou o conteúdo oralmente sem dificuldade.",
        "explicacao": "FALSO POSITIVO: o aluno domina o assunto. Acusar só pelo detector "
                      "teria sido injusto.",
    },
    {
        "aluno": "Isabela Torres",
        "pergunta": "O que é uma lista em Python?",
        "resposta": "Uma lista é uma estrutura de dados mutável e ordenada que armazena "
                    "múltiplos elementos. Suporta indexação, fatiamento e compreensão de "
                    "listas, como em [x**2 for x in range(5)].",
        "usou_ia": True,
        "detector": 30,
        "evidencia": "Compreensão de listas ainda não foi ensinada na turma. "
                     "Isabela não soube explicar o que o código faz.",
        "explicacao": "FALSO NEGATIVO: o detector deu nota baixa, mas o conteúdo estava "
                      "muito além do que foi ensinado.",
    },
    {
        "aluno": "João Vieira",
        "pergunta": "Qual a função da raiz de uma planta?",
        "resposta": "A raiz fixa a planta no solo e absorve água e sais minerais. "
                    "Também pode guardar nutrientes, como na cenoura.",
        "usou_ia": False,
        "detector": 35,
        "evidencia": "O histórico mostra digitação gradual por 8 minutos e a resposta "
                     "bate com o que foi dado em aula.",
        "explicacao": "Resposta humana e correta.",
    },
]

AVALIACOES = {
    1: DIA_1,
    2: DIA_2,
}
