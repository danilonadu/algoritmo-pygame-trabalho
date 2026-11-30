"""Detector de IA: calcula um NÍVEL DE SUSPEITA (nunca uma certeza).

A análise compara a resposta atual com o histórico do aluno. Cada fator
soma (ou subtrai) pontos; o total vira um indicador de 0 a 100.
"""
from src import historico
from src.funcoes import limitar_valor

LIMITE_MODERADA = 35
LIMITE_ALTA = 65

AVISO = "Indício, não prova: confirme com evidências."


def conteudo_maximo_do_periodo(periodo):
    """Complexidade (1 a 5) que se espera ver, no máximo, em um período."""
    return min(5, 2 + periodo // 3)


def classificar_suspeita(valor):
    """Converte a pontuação (0-100) em 'Baixa', 'Moderada' ou 'Alta' suspeita."""
    if valor < LIMITE_MODERADA:
        return "Baixa suspeita"
    if valor < LIMITE_ALTA:
        return "Suspeita moderada"
    return "Alta suspeita"


def analisar(caso):
    """Analisa um caso e devolve um dicionário com pontuação, nível e fatores.

    Retorno: {"pontuacao": int, "nivel": str, "fatores": [(texto, pontos)], "aviso": str}
    """
    resumo = historico.resumir_aluno(caso)
    fatores = []


    pontos = limitar_valor(resumo["salto"], 0, 35)
    if pontos > 0:
        fatores.append(("Nota atual bem acima da média das provas", round(pontos)))


    esperado = 1 + resumo["media_geral"] / 25
    excesso = caso["complexidade"] - esperado
    if excesso > 0:
        pontos_c = limitar_valor(excesso * 14, 0, 28)
        fatores.append(("Resposta mais complexa que o habitual", round(pontos_c)))
        pontos += pontos_c

   
    dif_atividades = caso["nota_atual"] - resumo["media_atividades"] - 15
    if dif_atividades > 0:
        pontos_a = limitar_valor(dif_atividades * 0.6, 0, 15)
        fatores.append(("Atividades não mostram esse nível", round(pontos_a)))
        pontos += pontos_a

  
    if excesso > 0.5:
        pontos_d = (caso["dificuldade"] - 1) * 5
        if pontos_d > 0:
            fatores.append(("Questão difícil respondida acima do nível", pontos_d))
            pontos += pontos_d


    if caso["complexidade"] > conteudo_maximo_do_periodo(caso["periodo"]):
        fatores.append(("Conteúdo avançado para o {}º período".format(caso["periodo"]), 12))
        pontos += 12


    if resumo["tendencia"] == "subindo" and pontos > 0:
        fatores.append(("Histórico mostra melhora gradual", -8))
        pontos -= 8

    valor = int(limitar_valor(round(pontos), 0, 100))
    return {
        "pontuacao": valor,
        "nivel": classificar_suspeita(valor),
        "fatores": fatores,
        "aviso": AVISO,
    }
