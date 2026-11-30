"""Banco de questões, casos e mensagens do Professor.exe.

Tudo aqui é lista/dicionário simples: para criar um caso novo, copie um
dicionário existente, troque os valores e adicione na lista do nível.

Campos de cada caso:
    aluno, periodo      -> identificação e período atual do aluno
    provas, atividades  -> históricos de notas (0 a 100)
    dificuldade         -> dificuldade da questão (1 fácil, 2 média, 3 difícil)
    complexidade        -> complexidade da resposta (1 muito simples ... 5 extremamente avançada)
    nota_atual          -> nota que a resposta receberia agora
    pergunta, resposta, mensagem (do aluno), justificativa (do aluno)
    usou_ia             -> verdade do caso (o jogador não vê)
    tipo                -> ver TIPOS_SITUACAO
    evidencia, explicacao -> investigação e feedback
"""
import random

NIVEIS_RESPOSTA = {
    1: "muito simples",
    2: "simples",
    3: "intermediária",
    4: "avançada",
    5: "extremamente avançada",
}

NOMES_DIFICULDADE_QUESTAO = {1: "Fácil", 2: "Intermediária", 3: "Difícil"}

TIPOS_SITUACAO = {
    "normal_honesto": "Resposta humana, sem nada fora do comum.",
    "ia_evidente": "Uso de IA com vários sinais claros.",
    "ia_disfarcada": "Uso de IA escondido: o detector pode não perceber.",
    "legitimo_suspeito": "Parece suspeito, mas é legítimo (aluno dedicado, monitor, evolução real).",
}

# Situações usadas como pistas de roteiro (e documentação do banco).
SITUACOES_SUSPEITAS = [
    "Texto colado de uma só vez em poucos segundos.",
    "Citação de livro ou autor que não existe.",
    "Vocabulário muito acima do que o aluno costuma usar.",
    "Conteúdo que ainda não foi ensinado no período.",
    "Aluno não consegue explicar a própria resposta oralmente.",
    "Nota muito acima da média histórica e das atividades.",
]
SITUACOES_LEGITIMAS = [
    "Aluno monitor da disciplina que domina o assunto.",
    "Aluno que evoluiu aos poucos e fez monitoria.",
    "Aluno que sempre escreve de forma organizada.",
    "Aluno que estudou em grupo e usa as mesmas expressões do grupo.",
    "Aluno que voltou de uma doença e recuperou o rendimento.",
]

# Reações do aluno depois da decisão do professor.
REACOES = {
    "aceito_honesto": [
        "Obrigado(a), professor! Estudei bastante.",
        "Ufa, achei que ia dar problema. Valeu!",
        "Que bom que confiou no meu trabalho.",
    ],
    "aceito_culpado": [
        "(O aluno sai da sala sem dizer nada...)",
        "Uau, nota alta com pouco esforço. Foi fácil.",
        "(O aluno sorri discretamente e guarda o celular.)",
    ],
    "acusado_honesto": [
        "Professor, eu juro que fiz sozinho(a)! Isso é injusto.",
        "Eu estudei a semana toda... e agora duvidam de mim?",
        "Vou levar isso à coordenação. Não fiz nada de errado.",
    ],
    "acusado_culpado": [
        "Eu... posso explicar. Usei uma ferramenta, mas só uma vez.",
        "Tá bom, eu copiei. Desculpa, professor.",
        "Fiquei com medo de ir mal e acabei colando a resposta.",
    ],
}

# ---------------------------------------------------------------- FÁCEIS
CASOS_FACEIS = [
    {
        "aluno": "Ana Souza", "periodo": 1,
        "provas": [55, 60, 58], "atividades": [60, 57],
        "dificuldade": 1, "complexidade": 2, "nota_atual": 58,
        "pergunta": "O que é uma variável em programação?",
        "resposta": "Variavel é tipo uma caixinha onde o computador guarda um valor, "
                    "tipo um número ou uma palavra. Dá pra mudar o valor depois, "
                    "por isso chama variável.",
        "mensagem": "Professor, fiz do jeito que entendi, tá bom?",
        "justificativa": "Usei o exemplo da caixinha que o senhor deu na aula.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "O histórico do documento mostra digitação gradual durante "
                     "12 minutos, com várias correções.",
        "explicacao": "Texto informal, com marcas de escrita humana e compatível "
                      "com o histórico da aluna.",
    },
    {
        "aluno": "Bruno Lima", "periodo": 2,
        "provas": [50, 55, 52], "atividades": [48, 55],
        "dificuldade": 1, "complexidade": 5, "nota_atual": 98,
        "pergunta": "Explique o que é fotossíntese.",
        "resposta": "A fotossíntese é um processo bioquímico multifacetado, fundamental "
                    "para a manutenção da vida no planeta. Em suma, trata-se da conversão "
                    "de energia luminosa em energia química, de forma eficiente e sustentável.",
        "mensagem": "Pesquisei bastante em casa, professor.",
        "justificativa": "Li vários materiais e escrevi com minhas palavras.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "O texto inteiro foi colado de uma só vez, em 5 segundos. "
                     "Bruno não soube explicar a palavra 'bioquímico'.",
        "explicacao": "Nota 98 para quem tira ~52, vocabulário nunca usado antes e "
                      "texto colado: vários sinais juntos.",
    },
    {
        "aluno": "Elisa Rocha", "periodo": 1,
        "provas": [45, 50, 48], "atividades": [50, 46],
        "dificuldade": 1, "complexidade": 1, "nota_atual": 47,
        "pergunta": "Cite dois estados da matéria.",
        "resposta": "Os estados da matéria são sólido e líquido. Gasoso tbm mas aí "
                    "seria 3, eu esqueci de contar kk",
        "mensagem": "Foi mal pela bagunça, professor kkk",
        "justificativa": "Escrevi correndo, o tempo tava acabando.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "A resposta foi escrita em sala, com tempo cronometrado.",
        "explicacao": "Resposta com erros e informalidade, nota igual ao histórico: "
                      "claramente humana.",
    },
    {
        "aluno": "Diego Alves", "periodo": 3,
        "provas": [60, 58, 62], "atividades": [55, 60],
        "dificuldade": 1, "complexidade": 5, "nota_atual": 95,
        "pergunta": "Para que serve um laço de repetição (for)?",
        "resposta": "O laço for permite repetir um bloco de código várias vezes. "
                    "Segundo Silva (2019) em 'Algoritmos Modernos', ele reduz erros "
                    "e melhora a eficiência do código.",
        "mensagem": "Coloquei até a referência, professor!",
        "justificativa": "Vi a citação num material de estudo.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "O livro 'Algoritmos Modernos' de Silva (2019) não existe. "
                     "Diego não soube explicar de onde tirou a citação.",
        "explicacao": "Citação inventada é um erro típico de IA, somada ao salto "
                      "de ~60 para 95.",
    },
    {
        "aluno": "Marina Dias", "periodo": 2,
        "provas": [52, 49, 55], "atividades": [50, 53],
        "dificuldade": 1, "complexidade": 5, "nota_atual": 96,
        "pergunta": "O que é um algoritmo?",
        "resposta": "Em síntese, um algoritmo é um conjunto finito, ordenado e não "
                    "ambíguo de instruções que, quando executadas, solucionam uma "
                    "classe de problemas de maneira determinística e reprodutível.",
        "mensagem": "Tá bem escrito, né? Me esforcei!",
        "justificativa": "Reescrevi umas vezes até ficar bom.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "Sem rascunho: o texto apareceu pronto e sem nenhuma correção. "
                     "Oralmente, Marina disse que 'determinístico' era 'tipo rápido'.",
        "explicacao": "Linguagem técnica muito acima do histórico e sem rascunho.",
    },
    {
        "aluno": "Lucas Prado", "periodo": 1,
        "provas": [60, 62, 59], "atividades": [61, 60],
        "dificuldade": 1, "complexidade": 2, "nota_atual": 61,
        "pergunta": "Para que serve o comando print() em Python?",
        "resposta": "O print serve pra mostrar uma coisa na tela, tipo um texto ou o "
                    "resultado de uma conta.",
        "mensagem": "Essa eu sabia!",
        "justificativa": "Pratiquei no computador de casa.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "O histórico mostra digitação contínua por 6 minutos.",
        "explicacao": "Resposta simples, coerente com o histórico e sem sinais de cópia.",
    },
    {
        "aluno": "Paula Reis", "periodo": 4,
        "provas": [88, 92, 90], "atividades": [91, 89],
        "dificuldade": 1, "complexidade": 4, "nota_atual": 94,
        "pergunta": "Qual a diferença entre uma lista e uma tupla em Python?",
        "resposta": "A lista é mutável, então posso adicionar e remover itens. A tupla "
                    "é imutável: depois de criada não muda. Uso tupla quando os dados "
                    "não devem ser alterados.",
        "mensagem": "Revisei bastante esse tópico.",
        "justificativa": "Sempre faço resumos antes das provas.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "Paula escreve assim em todas as provas e explicou a resposta "
                     "oralmente com facilidade.",
        "explicacao": "Resposta organizada, mas compatível com uma aluna de média 90. "
                      "Nota alta sozinha não é prova de IA.",
    },
    {
        "aluno": "Rafael Gomes", "periodo": 2,
        "provas": [47, 52, 50], "atividades": [49, 51],
        "dificuldade": 1, "complexidade": 5, "nota_atual": 97,
        "pergunta": "O que é uma função?",
        "resposta": "Uma função é um bloco de código reutilizável que encapsula uma "
                    "lógica específica, recebe parâmetros, processa-os e retorna um "
                    "resultado, promovendo modularidade e manutenibilidade.",
        "mensagem": "Estudei muito, professor!",
        "justificativa": "Passei a noite lendo sobre isso.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "O texto foi colado de uma só vez. Rafael não sabe dizer o que "
                     "é 'manutenibilidade'.",
        "explicacao": "Salto de ~50 para 97 e vocabulário que o aluno não domina.",
    },
    {
        "aluno": "Sofia Lins", "periodo": 1,
        "provas": [70, 68, 72], "atividades": [69, 71],
        "dificuldade": 1, "complexidade": 3, "nota_atual": 71,
        "pergunta": "Explique o que é um loop infinito.",
        "resposta": "É quando o laço nunca termina porque a condição continua sempre "
                    "verdadeira. O programa fica travado repetindo a mesma coisa.",
        "mensagem": "Já travei meu programa assim uma vez, kkk.",
        "justificativa": "Lembrei do erro que cometi no laboratório.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "O histórico mostra digitação gradual e a resposta bate com o "
                     "exemplo visto em aula.",
        "explicacao": "Nota e estilo iguais ao habitual. Nada fora do padrão.",
    },
    {
        "aluno": "Tiago Braga", "periodo": 3,
        "provas": [55, 58, 54], "atividades": [57, 52],
        "dificuldade": 1, "complexidade": 5, "nota_atual": 99,
        "pergunta": "O que é uma condição (if)?",
        "resposta": "Claro! Aqui está a resposta: o comando if permite que um programa "
                    "tome decisões, executando um bloco de código somente se uma "
                    "condição for verdadeira. Espero ter ajudado!",
        "mensagem": "Fiz tudo sozinho.",
        "justificativa": "Foi só ler o livro.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "O texto começa com 'Claro! Aqui está a resposta' e termina com "
                     "'Espero ter ajudado!': a frase do chatbot foi colada junto.",
        "explicacao": "Sinal explícito de chatbot no texto, além do salto de nota.",
    },
]

# ---------------------------------------------------------------- MÉDIAS
CASOS_MEDIOS = [
    {
        "aluno": "Felipe Costa", "periodo": 3,
        "provas": [58, 62, 60], "atividades": [60, 64],
        "dificuldade": 2, "complexidade": 3, "nota_atual": 64,
        "pergunta": "O que é um algoritmo?",
        "resposta": "Algoritmo é uma sequencia de passos pra resolver um problema. "
                    "Tipo uma receita de bolo, que tem ordem e cada passo precisa ser claro.",
        "mensagem": "Usei a mesma comparação que o senhor fez na semana passada.",
        "justificativa": "A receita de bolo ajuda a lembrar.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "Felipe usou a mesma analogia em aula, na semana passada. "
                     "O histórico mostra digitação gradual.",
        "explicacao": "Nota dentro da média dele e analogia que ele realmente já tinha usado.",
    },
    {
        "aluno": "Gabriela Nunes", "periodo": 4,
        "provas": [60, 55, 62], "atividades": [58, 60],
        "dificuldade": 2, "complexidade": 4, "nota_atual": 85,
        "pergunta": "Explique a diferença entre clima e tempo.",
        "resposta": "Tempo refere-se às condições atmosféricas em um momento específico, "
                    "enquanto clima representa o padrão médio observado ao longo de décadas. "
                    "Ambos são conceitos distintos, porém complementares.",
        "mensagem": "Ficou bom, né? Tava inspirada hoje.",
        "justificativa": "Eu sei a diferença, só nunca soube explicar tão bem.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "O histórico mostra o texto colado de uma só vez. Quando perguntada "
                     "oralmente, Gabriela não soube repetir a explicação.",
        "explicacao": "Salto de ~59 para 85 sem rascunho e sem conseguir explicar oralmente.",
    },
    {
        "aluno": "Hugo Pires", "periodo": 5,
        "provas": [75, 80, 78], "atividades": [82, 79],
        "dificuldade": 2, "complexidade": 5, "nota_atual": 96,
        "pergunta": "Por que a água do mar é salgada?",
        "resposta": "Os rios carregam sais minerais das rochas até o oceano. Com a "
                    "evaporação, a água sai e o sal permanece, acumulando-se ao longo "
                    "de milhões de anos por um processo contínuo de lixiviação e deposição.",
        "mensagem": "Sou monitor de ciências, professor.",
        "justificativa": "Esse assunto eu já expliquei para a turma na monitoria.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "Hugo é monitor de ciências. O histórico mostra digitação contínua "
                     "e ele explicou 'lixiviação' oralmente sem dificuldade.",
        "explicacao": "FALSO POSITIVO em potencial: o aluno domina o assunto. Acusar só "
                      "pelo detector seria injusto.",
    },
    {
        "aluno": "Isabela Torres", "periodo": 2,
        "provas": [50, 48, 55], "atividades": [52, 50],
        "dificuldade": 2, "complexidade": 5, "nota_atual": 92,
        "pergunta": "O que é uma lista em Python?",
        "resposta": "Uma lista é uma estrutura de dados mutável e ordenada que armazena "
                    "múltiplos elementos. Suporta indexação, fatiamento e compreensão de "
                    "listas, como em [x**2 for x in range(5)].",
        "mensagem": "Procurei exemplos na internet, mas escrevi eu mesma.",
        "justificativa": "Gosto de aprender coisas além da aula.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "Compreensão de listas ainda não foi ensinada na turma. "
                     "Isabela não soube explicar o que o código faz.",
        "explicacao": "Conteúdo muito além do período e do histórico, sem domínio oral.",
    },
    {
        "aluno": "João Vieira", "periodo": 6,
        "provas": [80, 84, 82], "atividades": [85, 83],
        "dificuldade": 2, "complexidade": 4, "nota_atual": 86,
        "pergunta": "Qual a função da raiz de uma planta?",
        "resposta": "A raiz fixa a planta no solo e absorve água e sais minerais. "
                    "Também pode armazenar nutrientes, como na cenoura e na beterraba.",
        "mensagem": "Essa foi tranquila.",
        "justificativa": "Caiu o que estudamos no laboratório.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "O histórico mostra digitação gradual por 8 minutos e a resposta "
                     "bate com o que foi dado em aula.",
        "explicacao": "Resposta humana, correta e compatível com a média do aluno.",
    },
    {
        "aluno": "Karen Oliveira", "periodo": 8,
        "provas": [85, 88, 90], "atividades": [87, 90],
        "dificuldade": 2, "complexidade": 5, "nota_atual": 95,
        "pergunta": "Explique o que é recursão e dê um exemplo.",
        "resposta": "Recursão é a técnica em que uma função resolve um problema "
                    "chamando a si mesma com uma instância menor dele, até atingir um "
                    "caso base. Exemplo: fatorial(n) = n * fatorial(n-1), com fatorial(0) = 1.",
        "mensagem": "Já conhecia bem esse conteúdo.",
        "justificativa": "Sou uma aluna dedicada, professor.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "O texto foi colado em partes. Karen não soube explicar por que "
                     "o caso base é necessário.",
        "explicacao": "FALSO NEGATIVO: boa aluna, nota 'normal' para ela, então o detector "
                      "relaxa. A evidência mostrou a cola.",
    },
    {
        "aluno": "Leonardo Matos", "periodo": 4,
        "provas": [40, 45, 42], "atividades": [44, 41],
        "dificuldade": 2, "complexidade": 2, "nota_atual": 44,
        "pergunta": "O que é um dicionário em Python?",
        "resposta": "Dicionário guarda dados em pares, tipo chave e valor. Tipo nome "
                    "e telefone. Eu esqueci como cria mas acho que usa chaves.",
        "mensagem": "Estudei pouco, vou ser sincero.",
        "justificativa": "Não deu tempo de revisar tudo.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "O histórico mostra digitação lenta e várias pausas.",
        "explicacao": "Resposta incompleta e honesta: nota baixa não é motivo de suspeita.",
    },
    {
        "aluno": "Mariana Cunha", "periodo": 3,
        "provas": [48, 50, 52], "atividades": [55, 60],
        "dificuldade": 2, "complexidade": 4, "nota_atual": 78,
        "pergunta": "Explique o que são parâmetros de uma função.",
        "resposta": "Parâmetros são as variáveis que a função recebe para trabalhar. "
                    "Por exemplo, em soma(a, b), a e b são parâmetros e, quando eu chamo "
                    "soma(2, 3), os valores 2 e 3 são os argumentos.",
        "mensagem": "Comecei a ir na monitoria e melhorou muito!",
        "justificativa": "Fiz todos os exercícios da lista nas últimas semanas.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "Mariana frequenta a monitoria há 5 semanas. O documento mostra "
                     "digitação gradual com 3 reescritas.",
        "explicacao": "As atividades mostram melhora progressiva (55 → 60). Evolução real "
                      "parece suspeita, mas as notas vinham subindo.",
    },
    {
        "aluno": "Nelson Ribeiro", "periodo": 5,
        "provas": [62, 60, 65], "atividades": [63, 61],
        "dificuldade": 2, "complexidade": 5, "nota_atual": 97,
        "pergunta": "Qual a vantagem de usar funções em um programa?",
        "resposta": "Segundo Pereira e Matos (2021), no livro 'Fundamentos de Código "
                    "Limpo', funções promovem reuso, legibilidade e testabilidade, "
                    "reduzindo a complexidade ciclomática do sistema.",
        "mensagem": "Coloquei a referência certinha!",
        "justificativa": "Peguei o livro na biblioteca.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "A biblioteca não possui esse livro e não há autores com esse nome. "
                     "Nelson não soube explicar 'complexidade ciclomática'.",
        "explicacao": "Referência fabricada + vocabulário avançado + salto de nota.",
    },
    {
        "aluno": "Otávio Sena", "periodo": 4,
        "provas": [65, 60, 63], "atividades": [62, 66],
        "dificuldade": 2, "complexidade": 5, "nota_atual": 88,
        "pergunta": "Para que serve o comando break em um laço?",
        "resposta": "O break interrompe imediatamente o laço, saindo dele. Já o comando "
                    "continue, em Python, encerra o programa inteiro quando a condição é "
                    "atendida, o que é útil para otimização.",
        "mensagem": "Acho que acertei tudo.",
        "justificativa": "Estudei pelo resumo que achei.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "Texto colado em duas partes. O erro sobre o continue foi explicado "
                     "pelo aluno como 'foi o que apareceu na resposta'.",
        "explicacao": "Texto fluente com erro conceitual confiante, típico de IA, e nota "
                      "muito acima do histórico.",
    },
]

# ---------------------------------------------------------------- DIFÍCEIS
CASOS_DIFICEIS = [
    {
        "aluno": "Patrícia Lacerda", "periodo": 7,
        "provas": [90, 92, 95], "atividades": [93, 94],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 97,
        "pergunta": "Compare a complexidade de busca linear e busca binária.",
        "resposta": "A busca linear percorre a lista item a item: O(n). A binária exige "
                    "lista ordenada e divide o espaço pela metade a cada passo: O(log n). "
                    "Para listas pequenas ou desordenadas, a linear pode compensar.",
        "mensagem": "Participei da olimpíada de programação este ano.",
        "justificativa": "Esse tema foi treino da olimpíada.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "Patrícia foi medalhista na olimpíada da universidade e resolveu "
                     "um exemplo no quadro sem hesitar.",
        "explicacao": "Aluna de alto rendimento com resposta coerente com sua trajetória. "
                      "Escrever muito bem não é prova de IA.",
    },
    {
        "aluno": "Rodrigo Teles", "periodo": 5,
        "provas": [68, 70, 65], "atividades": [66, 70],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 90,
        "pergunta": "Explique o que é programação orientada a objetos.",
        "resposta": "A POO organiza o software em objetos que combinam estado e "
                    "comportamento. Seus pilares, encapsulamento, herança, polimorfismo e "
                    "abstração, favorecem a coesão e reduzem o acoplamento entre módulos.",
        "mensagem": "Fiz um curso online esse mês, por isso fui bem.",
        "justificativa": "O curso online explica exatamente isso.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "O curso citado não aborda 'coesão e acoplamento'. O texto foi colado "
                     "e Rodrigo não soube dar exemplo de herança.",
        "explicacao": "A justificativa parecia plausível, mas o curso não cobre o conteúdo "
                      "e ele não domina o assunto. Vale confrontar a justificativa.",
    },
    {
        "aluno": "Sabrina Moura", "periodo": 6,
        "provas": [55, 58, 60], "atividades": [60, 63],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 85,
        "pergunta": "O que é recursividade de cauda?",
        "resposta": "É quando a chamada recursiva é a última operação da função, sem "
                    "cálculo pendente depois dela. Assim o compilador pode reaproveitar a "
                    "pilha de chamadas e evitar estouro de pilha.",
        "mensagem": "Estudei esse tema por semanas, professor.",
        "justificativa": "Reescrevi essa resposta três vezes até ficar clara.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "O documento mostra três versões salvas ao longo de dois dias e "
                     "Sabrina entregou um rascunho em papel.",
        "explicacao": "Melhora gradual e rascunhos comprovam o esforço. Sem investigar, "
                      "seria fácil acusá-la injustamente.",
    },
    {
        "aluno": "Tales Barbosa", "periodo": 8,
        "provas": [88, 90, 86], "atividades": [89, 91],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 95,
        "pergunta": "Explique o problema da parada (halting problem).",
        "resposta": "O problema da parada pergunta se existe um algoritmo que decide, para "
                    "qualquer programa e entrada, se ele termina. Turing provou, por "
                    "diagonalização, que tal algoritmo não pode existir.",
        "mensagem": "É um assunto que eu gosto.",
        "justificativa": "Já tinha lido sobre isso antes.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "O texto foi colado em três blocos. Tales não soube explicar o que "
                     "é 'diagonalização' e disse que 'só copiou a ideia'.",
        "explicacao": "FALSO NEGATIVO: bom aluno, então a nota alta não destoa do histórico. "
                      "Só a evidência revelou o problema.",
    },
    {
        "aluno": "Úrsula Teixeira", "periodo": 3,
        "provas": [52, 50, 55], "atividades": [50, 54],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 94,
        "pergunta": "O que é uma árvore binária de busca?",
        "resposta": "É uma estrutura hierárquica em que cada nó tem até dois filhos: os "
                    "menores ficam à esquerda e os maiores à direita. Isso permite buscas "
                    "com custo médio logarítmico, desde que a árvore esteja balanceada.",
        "mensagem": "Digitei tudo na hora, pode ver o histórico.",
        "justificativa": "Eu mesma escrevi, sem cola.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "A digitação parece gradual, mas com velocidade perfeitamente constante "
                     "e sem erros: ela digitou olhando outra tela. Árvores ainda não foram "
                     "ensinadas e ela não soube desenhar uma.",
        "explicacao": "A digitação gradual enganou, mas o conteúdo está fora do período e a "
                      "aluna não domina o assunto.",
    },
    {
        "aluno": "Vítor Alcântara", "periodo": 4,
        "provas": [60, 62, 58], "atividades": [61, 59],
        "dificuldade": 3, "complexidade": 4, "nota_atual": 75,
        "pergunta": "Explique o que é uma pilha (stack).",
        "resposta": "A pilha é uma estrutura que segue a regra LIFO: o último elemento "
                    "que entra é o primeiro que sai. Como uma pilha de pratos. Usamos push "
                    "para inserir e pop para remover.",
        "mensagem": "Estudei em grupo, a gente repetiu bastante esse exemplo.",
        "justificativa": "Os pratos foram o exemplo do nosso grupo de estudo.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "Outros dois colegas do grupo usaram o mesmo exemplo, mas Vítor "
                     "explicou push e pop no quadro com segurança.",
        "explicacao": "Respostas parecidas entre colegas de um grupo de estudo não são "
                      "prova de IA. Ele demonstrou o conhecimento.",
    },
    {
        "aluno": "Wanessa Pinto", "periodo": 9,
        "provas": [78, 80, 82], "atividades": [80, 81],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 92,
        "pergunta": "O que são testes unitários e por que usá-los?",
        "resposta": "Testes unitários verificam pequenas partes do código isoladamente, "
                    "como funções. Facilitam encontrar erros cedo e dão segurança para "
                    "mudar o programa sem quebrar o que já funcionava.",
        "mensagem": "Já usei testes no meu estágio.",
        "justificativa": "Uso isso no trabalho todo dia.",
        "usou_ia": False, "tipo": "normal_honesto",
        "evidencia": "Wanessa estagia em uma empresa de software e mostrou testes que "
                     "escreveu.",
        "explicacao": "Nota alta, mas dentro do que se espera para o período e para a "
                      "experiência dela.",
    },
    {
        "aluno": "Xavier Duarte", "periodo": 5,
        "provas": [70, 45, 72], "atividades": [68, 50],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 90,
        "pergunta": "Explique o que é um grafo e cite uma aplicação.",
        "resposta": "Um grafo é um conjunto de vértices ligados por arestas. É usado para "
                    "modelar redes, como mapas de ruas: cada cruzamento é um vértice e cada "
                    "rua é uma aresta, permitindo calcular o menor caminho.",
        "mensagem": "Fiquei doente no meio do semestre, mas recuperei tudo.",
        "justificativa": "Estudei com o material que a monitoria me passou.",
        "usou_ia": False, "tipo": "legitimo_suspeito",
        "evidencia": "O aluno apresentou atestado médico de 3 semanas (explica a queda "
                     "nas notas). Explicou o algoritmo de menor caminho no quadro.",
        "explicacao": "FALSO POSITIVO: notas irregulares por doença confundem a análise. "
                      "Contexto e conversa com o aluno fazem diferença.",
    },
    {
        "aluno": "Yasmin Cardoso", "periodo": 7,
        "provas": [66, 64, 68], "atividades": [65, 67],
        "dificuldade": 3, "complexidade": 4, "nota_atual": 78,
        "pergunta": "Qual a diferença entre processo e thread?",
        "resposta": "Um processo é um programa em execução com seu próprio espaço de "
                    "memória. Threads são fluxos de execução dentro de um processo e "
                    "compartilham a mesma memória, o que as torna mais leves.",
        "mensagem": "Acho que fui bem.",
        "justificativa": "Li no material da disciplina.",
        "usou_ia": True, "tipo": "ia_disfarcada",
        "evidencia": "O texto é quase idêntico a uma resposta gerada por IA a esta mesma "
                     "pergunta. Yasmin admitiu que 'reescreveu só um pouco'.",
        "explicacao": "Uso moderado de IA: nota apenas um pouco acima do histórico, por isso "
                      "o detector não levantou suspeita. A evidência revelou.",
    },
    {
        "aluno": "Zeca Fontes", "periodo": 6,
        "provas": [58, 60, 55], "atividades": [57, 60],
        "dificuldade": 3, "complexidade": 5, "nota_atual": 93,
        "pergunta": "O que é programação dinâmica?",
        "resposta": "Programação dinâmica resolve problemas dividindo-os em subproblemas "
                    "sobrepostos e armazenando resultados já calculados (memoização) para "
                    "evitar recomputação, garantindo soluções ótimas em estrutura ótima.",
        "mensagem": "Vi um vídeo e entendi.",
        "justificativa": "O vídeo era muito bom.",
        "usou_ia": True, "tipo": "ia_evidente",
        "evidencia": "Texto colado em 3 segundos. Zeca não soube dizer o que é "
                     "'memoização' e o conteúdo só é visto em período mais avançado.",
        "explicacao": "Nota muito acima do histórico, conteúdo fora do período e sem domínio.",
    },
]

BANCO = {
    "facil": CASOS_FACEIS,
    "medio": CASOS_MEDIOS,
    "dificil": CASOS_DIFICEIS,
}


def sortear_casos(dificuldade, quantidade, rng=None):
    """Sorteia 'quantidade' casos diferentes do nível, em ordem aleatória.

    Se pedir mais casos do que o nível tem, devolve todos embaralhados.
    """
    if rng is None:
        rng = random
    casos = list(BANCO[dificuldade])
    quantidade = min(quantidade, len(casos))
    return rng.sample(casos, quantidade)


def sortear_reacao(chave, rng=None):
    """Escolhe uma reação aleatória do aluno (chaves de REACOES)."""
    if rng is None:
        rng = random
    return rng.choice(REACOES[chave])
