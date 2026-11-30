"""Regras do Professor.exe: estado da partida, decisões, pontuação e reputação."""
import random

from src import questoes, detector_ia, historico

TOTAL_DIAS = 2
CASOS_POR_DIA = 5
REPUTACAO_INICIAL = 70
REPUTACAO_MAXIMA = 100

PONTOS_ACERTO = 10
BONUS_EVIDENCIA = 5
BONUS_TENTATIVA_ECONOMIZADA = 2
PONTOS_ACUSACAO_INJUSTA = -15
PONTOS_IRREGULARIDADE_IGNORADA = -10
REP_ACERTO = 5
REP_ACUSACAO_INJUSTA = -20
REP_IRREGULARIDADE_IGNORADA = -10

# Tentativas do detector POR DIA (menos tentativas que casos: é preciso escolher!).
DIFICULDADES = {
    "facil": {"nome": "Fácil", "tentativas": 4, "minimo": 60, "bonus": 0,
              "descricao": "Casos evidentes. Quase sempre dá para decidir com o histórico."},
    "medio": {"nome": "Médio", "tentativas": 3, "minimo": 70, "bonus": 2,
              "descricao": "Exige comparar a resposta com o histórico do aluno."},
    "dificil": {"nome": "Difícil", "tentativas": 2, "minimo": 80, "bonus": 5,
                "descricao": "Casos ambíguos: o detector erra e as aparências enganam."},
}
ORDEM_DIFICULDADES = ["facil", "medio", "dificil"]


def recursos_do_dia(dia):
    """Quantidade de buscas de evidência disponíveis no dia (diminui a cada dia)."""
    return max(1, 4 - dia)


def resetar_avaliacao(estado):
    """Limpa os dados da avaliação atual (detector, evidência, aviso, resultado)."""
    estado["detector_usado"] = False
    estado["analise"] = None
    estado["evidencia_vista"] = False
    estado["aviso"] = ""
    estado["resultado"] = None


def iniciar_dia(estado, dia):
    """Começa um dia: seleciona os casos, recarrega tentativas e recursos."""
    estado["dia"] = dia
    estado["indice"] = 0
    inicio = (dia - 1) * CASOS_POR_DIA
    estado["avaliacoes"] = estado["casos"][inicio:inicio + CASOS_POR_DIA]
    estado["recursos"] = recursos_do_dia(dia)
    estado["tentativas"] = DIFICULDADES[estado["dificuldade"]]["tentativas"]
    estado["bonus_dia"] = 0
    resetar_avaliacao(estado)


def criar_estado_inicial(dificuldade="medio", rng=None):
    """Cria uma partida nova no nível escolhido, com casos sorteados."""
    if rng is None:
        rng = random.Random()
    estado = {
        "dificuldade": dificuldade,
        "rng": rng,
        "casos": questoes.sortear_casos(dificuldade, CASOS_POR_DIA * TOTAL_DIAS, rng),
        "dia": 1,
        "indice": 0,
        "avaliacoes": [],
        "pontos": 0,
        "reputacao": REPUTACAO_INICIAL,
        "recursos": 0,
        "tentativas": 0,
        "acertos": 0,
        "erros": 0,
        "historico_casos": [],
        "bonus_dia": 0,
        "aviso": "",
        "resultado": None,
    }
    iniciar_dia(estado, 1)
    return estado


def avaliacao_atual(estado):
    """Devolve o caso que está sendo corrigido."""
    return estado["avaliacoes"][estado["indice"]]


def classificar_detector(valor):
    """Texto do nível de suspeita para uma pontuação do detector."""
    return detector_ia.classificar_suspeita(valor)


def consultar_detector(estado):
    """Usa uma tentativa do detector no caso atual.

    Consultar de novo o mesmo caso não gasta tentativa. Retorna False se
    não houver mais tentativas.
    """
    if estado["analise"] is not None:
        estado["aviso"] = ""
        return True
    if estado["tentativas"] <= 0:
        estado["aviso"] = "Sem tentativas do detector neste dia!"
        return False
    estado["tentativas"] -= 1
    estado["analise"] = detector_ia.analisar(avaliacao_atual(estado))
    estado["detector_usado"] = True
    estado["aviso"] = ""
    return True


def buscar_evidencia(estado):
    """Gasta 1 recurso para ver a evidência do caso atual."""
    if estado["evidencia_vista"]:
        estado["aviso"] = "Você já analisou as evidências desta avaliação."
        return False
    if estado["recursos"] <= 0:
        estado["aviso"] = "Sem recursos de investigação hoje!"
        return False
    estado["recursos"] -= 1
    estado["evidencia_vista"] = True
    estado["aviso"] = ""
    return True


def gerar_feedback(caso, correto, analise, evidencia_vista):
    """Monta as linhas de explicação mostradas depois da decisão."""
    resumo = historico.resumir_aluno(caso)
    linhas = [caso["explicacao"]]
    linhas.append("Histórico: média das provas {:.0f}, atividades {:.0f}, nota atual {} "
                  "({}).".format(resumo["media_provas"], resumo["media_atividades"],
                                 caso["nota_atual"], historico.descrever_salto(resumo["salto"])))
    linhas.append("Resposta {} para o {}º período; questão {}.".format(
        questoes.NIVEIS_RESPOSTA[caso["complexidade"]], caso["periodo"],
        questoes.NOMES_DIFICULDADE_QUESTAO[caso["dificuldade"]].lower()))
    if analise is not None:
        acertou = (analise["pontuacao"] >= 50) == caso["usou_ia"]
        if acertou:
            linhas.append("O detector indicou {}% ({}) e acertou, mas é só um indício."
                          .format(analise["pontuacao"], analise["nivel"].lower()))
        else:
            linhas.append("O detector indicou {}% ({}) e ERROU neste caso."
                          .format(analise["pontuacao"], analise["nivel"].lower()))
    if not correto and not evidencia_vista:
        linhas.append("Dica: buscar evidências antes de decidir teria ajudado.")
    return linhas


def decidir(estado, decisao):
    """Registra a decisão ('aceitar' ou 'investigar'), atualiza pontos e reputação."""
    caso = avaliacao_atual(estado)
    usou_ia = caso["usou_ia"]
    config = DIFICULDADES[estado["dificuldade"]]

    if decisao == "investigar" and usou_ia:
        titulo, correto = "Irregularidade identificada!", True
        pontos, reputacao = PONTOS_ACERTO, REP_ACERTO
        reacao = "acusado_culpado"
    elif decisao == "investigar":
        titulo, correto = "Acusação injusta!", False
        pontos, reputacao = PONTOS_ACUSACAO_INJUSTA, REP_ACUSACAO_INJUSTA
        reacao = "acusado_honesto"
    elif not usou_ia:
        titulo, correto = "Avaliação aceita corretamente!", True
        pontos, reputacao = PONTOS_ACERTO, REP_ACERTO
        reacao = "aceito_honesto"
    else:
        titulo, correto = "Irregularidade ignorada!", False
        pontos, reputacao = PONTOS_IRREGULARIDADE_IGNORADA, REP_IRREGULARIDADE_IGNORADA
        reacao = "aceito_culpado"

    bonus = 0
    if correto:
        bonus += config["bonus"]
        if estado["evidencia_vista"]:
            bonus += BONUS_EVIDENCIA
    pontos += bonus

    analise = estado["analise"]
    estado["pontos"] += pontos
    estado["reputacao"] = max(0, min(REPUTACAO_MAXIMA, estado["reputacao"] + reputacao))
    if correto:
        estado["acertos"] += 1
    else:
        estado["erros"] += 1

    suspeita = analise["pontuacao"] if analise is not None else None
    estado["historico_casos"].append({
        "aluno": caso["aluno"],
        "decisao": "Aceitou" if decisao == "aceitar" else "Investigou",
        "resultado": "Correto" if correto else "Erro",
        "pontos": pontos,
        "suspeita": suspeita,
    })

    ia_real = detector_ia.analisar(caso)["pontuacao"]
    estado["resultado"] = {
        "titulo": titulo,
        "correto": correto,
        "pontos": pontos,
        "reputacao": reputacao,
        "bonus": bonus,
        "detector_acertou": (ia_real >= 50) == usou_ia,
        "usou_ia": usou_ia,
        "reacao": questoes.sortear_reacao(reacao, estado["rng"]),
        "feedback": gerar_feedback(caso, correto, analise, estado["evidencia_vista"]),
        "explicacao": caso["explicacao"],
    }


def avancar(estado):
    """Vai para o próximo caso. Retorna a tela seguinte: correcao, fim_dia ou fim_jogo."""
    if estado["reputacao"] <= 0:
        return "fim_jogo"

    estado["indice"] += 1
    if estado["indice"] >= len(estado["avaliacoes"]):
        estado["bonus_dia"] = estado["tentativas"] * BONUS_TENTATIVA_ECONOMIZADA
        estado["pontos"] += estado["bonus_dia"]
        if estado["dia"] >= TOTAL_DIAS:
            return "fim_jogo"
        return "fim_dia"

    resetar_avaliacao(estado)
    return "correcao"


def resultado_final(estado):
    """Devolve ('vitoria' ou 'derrota', motivo) para a partida encerrada."""
    minimo = DIFICULDADES[estado["dificuldade"]]["minimo"]
    if estado["reputacao"] <= 0:
        return "derrota", "Sua reputação chegou a zero e você foi demitido(a)."
    if estado["pontos"] < minimo:
        return "derrota", "Pontuação abaixo do mínimo exigido ({} pontos).".format(minimo)
    return "vitoria", "Você atingiu a pontuação mínima ({}) mantendo a reputação.".format(minimo)


def classificar_professor(estado):
    """Frase de avaliação do desempenho final do jogador."""
    if estado["reputacao"] <= 0:
        return "Demitido(a): a reputação chegou a zero."
    if estado["pontos"] >= 130:
        return "Professor(a) exemplar: justo(a) e atento(a)!"
    if estado["pontos"] >= 80:
        return "Professor(a) atento(a), mas ainda dá para melhorar."
    return "Precisa melhorar: cuidado com as decisões precipitadas."
