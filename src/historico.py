"""Histórico acadêmico dos alunos: médias, tendência e comparações."""


def calcular_media(notas):
    """Média simples de uma lista de notas (0 se a lista estiver vazia)."""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def calcular_tendencia(notas):
    """Compara o começo e o fim do histórico: 'subindo', 'caindo' ou 'estável'."""
    if len(notas) < 2:
        return "estável"
    diferenca = notas[-1] - notas[0]
    if diferenca >= 5:
        return "subindo"
    if diferenca <= -5:
        return "caindo"
    return "estável"


def tem_oscilacao_forte(notas, limite=20):
    """Indica se o histórico tem uma variação enorme entre notas (ex.: 70 → 45)."""
    if len(notas) < 2:
        return False
    return max(notas) - min(notas) >= limite


def resumir_aluno(caso):
    """Monta um dicionário com os números do histórico de um aluno."""
    provas = caso["provas"]
    atividades = caso["atividades"]
    media_provas = calcular_media(provas)
    media_atividades = calcular_media(atividades)
    geral = calcular_media(provas + atividades)
    return {
        "media_provas": media_provas,
        "media_atividades": media_atividades,
        "media_geral": geral,
        "tendencia": calcular_tendencia(provas + atividades),
        "oscilacao": tem_oscilacao_forte(provas + atividades),
        "nota_atual": caso["nota_atual"],
        "salto": caso["nota_atual"] - media_provas,
    }


def descrever_salto(salto):
    """Texto curto descrevendo a diferença entre a nota atual e a média."""
    if salto >= 0:
        return "+{:.0f} pontos acima da média".format(salto)
    return "{:.0f} pontos abaixo da média".format(salto)
