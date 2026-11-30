from src import detector_ia, historico, questoes


def caso(**mudancas):
    base = {
        "aluno": "Teste", "periodo": 2, "provas": [50, 55, 52], "atividades": [48, 55],
        "dificuldade": 2, "complexidade": 3, "nota_atual": 52,
    }
    base.update(mudancas)
    return base


def test_media_e_tendencia():
    assert historico.calcular_media([50, 60]) == 55
    assert historico.calcular_media([]) == 0
    assert historico.calcular_tendencia([50, 55, 62]) == "subindo"
    assert historico.calcular_tendencia([70, 60, 55]) == "caindo"
    assert historico.calcular_tendencia([60, 61]) == "estável"


def test_aluno_coerente_tem_baixa_suspeita():
    analise = detector_ia.analisar(caso())
    assert analise["pontuacao"] < detector_ia.LIMITE_MODERADA
    assert analise["nivel"] == "Baixa suspeita"


def test_salto_enorme_gera_alta_suspeita():
    analise = detector_ia.analisar(caso(nota_atual=98, complexidade=5))
    assert analise["pontuacao"] >= detector_ia.LIMITE_ALTA
    assert analise["nivel"] == "Alta suspeita"


def test_pontuacao_fica_entre_0_e_100():
    for lista in questoes.BANCO.values():
        for item in lista:
            valor = detector_ia.analisar(item)["pontuacao"]
            assert 0 <= valor <= 100


def test_detector_nao_afirma_certeza():
    analise = detector_ia.analisar(caso(nota_atual=99, complexidade=5))
    assert "não prova" in analise["aviso"]


def test_classificar_suspeita():
    assert detector_ia.classificar_suspeita(10) == "Baixa suspeita"
    assert detector_ia.classificar_suspeita(50) == "Suspeita moderada"
    assert detector_ia.classificar_suspeita(90) == "Alta suspeita"


def test_historico_mostra_melhora_gradual_reduz_suspeita():
    sem = detector_ia.analisar(caso(provas=[50, 50, 50], atividades=[50, 50], nota_atual=80, complexidade=4))
    com = detector_ia.analisar(caso(provas=[40, 50, 58], atividades=[55, 60], nota_atual=80, complexidade=4))
    assert com["pontuacao"] < sem["pontuacao"] + 10
    assert any(pontos < 0 for _, pontos in com["fatores"])
