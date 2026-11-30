import random

from src import regras, questoes

HONESTO = questoes.CASOS_FACEIS[0]    # Ana Souza (não usou IA)
FRAUDE = questoes.CASOS_FACEIS[1]     # Bruno Lima (usou IA)


def estado_com(casos, dificuldade="medio"):
    estado = regras.criar_estado_inicial(dificuldade, random.Random(1))
    estado["avaliacoes"] = list(casos)
    return estado


def test_aceitar_aluno_honesto_aumenta_pontos():
    estado = estado_com([HONESTO, FRAUDE], "facil")
    regras.decidir(estado, "aceitar")
    assert estado["pontos"] == 10
    assert estado["reputacao"] == 75


def test_acusacao_injusta_diminui_reputacao():
    estado = estado_com([HONESTO, FRAUDE], "facil")
    regras.decidir(estado, "investigar")
    assert estado["pontos"] == -15
    assert estado["reputacao"] == 50


def test_investigar_fraude_com_evidencia_da_bonus():
    estado = estado_com([FRAUDE], "facil")
    regras.buscar_evidencia(estado)
    regras.decidir(estado, "investigar")
    assert estado["pontos"] == 15


def test_ignorar_irregularidade_penaliza():
    estado = estado_com([FRAUDE], "facil")
    regras.decidir(estado, "aceitar")
    assert estado["pontos"] == -10
    assert estado["reputacao"] == 60


def test_bonus_de_dificuldade_no_acerto():
    estado = estado_com([HONESTO], "dificil")
    regras.decidir(estado, "aceitar")
    assert estado["pontos"] == 15


def test_reputacao_nao_passa_de_100():
    estado = estado_com([HONESTO], "facil")
    estado["reputacao"] = 98
    regras.decidir(estado, "aceitar")
    assert estado["reputacao"] == 100


def test_tentativas_do_detector_sao_limitadas():
    estado = estado_com([HONESTO, FRAUDE, HONESTO, FRAUDE, HONESTO], "dificil")
    assert estado["tentativas"] == 2
    assert regras.consultar_detector(estado) is True
    assert estado["tentativas"] == 1
    # consultar o mesmo caso de novo não gasta tentativa
    assert regras.consultar_detector(estado) is True
    assert estado["tentativas"] == 1
    estado["tentativas"] = 0
    regras.resetar_avaliacao(estado)
    assert regras.consultar_detector(estado) is False
    assert estado["analise"] is None


def test_tentativas_por_dificuldade():
    assert regras.criar_estado_inicial("facil")["tentativas"] == 4
    assert regras.criar_estado_inicial("medio")["tentativas"] == 3
    assert regras.criar_estado_inicial("dificil")["tentativas"] == 2


def test_recursos_de_evidencia_sao_limitados():
    estado = estado_com([HONESTO], "facil")
    assert estado["recursos"] == 3
    assert regras.buscar_evidencia(estado) is True
    assert regras.buscar_evidencia(estado) is False
    regras.iniciar_dia(estado, 2)
    assert estado["recursos"] == 2


def test_historico_de_casos_registra_decisoes():
    estado = estado_com([HONESTO, FRAUDE], "facil")
    regras.consultar_detector(estado)
    regras.decidir(estado, "aceitar")
    registro = estado["historico_casos"][0]
    assert registro["aluno"] == "Ana Souza"
    assert registro["decisao"] == "Aceitou"
    assert registro["resultado"] == "Correto"
    assert registro["suspeita"] is not None


def test_bonus_por_tentativas_economizadas():
    estado = estado_com([HONESTO], "facil")
    regras.decidir(estado, "aceitar")
    tela = regras.avancar(estado)
    assert tela == "fim_dia"
    assert estado["bonus_dia"] == 4 * regras.BONUS_TENTATIVA_ECONOMIZADA


def test_resultado_final_vitoria_e_derrota():
    estado = estado_com([HONESTO], "facil")
    estado["pontos"] = 100
    assert regras.resultado_final(estado)[0] == "vitoria"
    estado["pontos"] = 10
    assert regras.resultado_final(estado)[0] == "derrota"
    estado["pontos"] = 100
    estado["reputacao"] = 0
    assert regras.resultado_final(estado)[0] == "derrota"


def test_partida_completa_termina():
    estado = regras.criar_estado_inicial("medio", random.Random(3))
    tela = "correcao"
    while tela != "fim_jogo":
        regras.decidir(estado, "aceitar")
        tela = regras.avancar(estado)
        if tela == "fim_dia":
            regras.iniciar_dia(estado, estado["dia"] + 1)
            tela = "correcao"
    assert len(estado["historico_casos"]) <= 10
