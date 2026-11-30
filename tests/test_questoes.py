import random

from src import questoes

CAMPOS = ["aluno", "periodo", "provas", "atividades", "dificuldade", "complexidade",
          "nota_atual", "pergunta", "resposta", "mensagem", "justificativa",
          "usou_ia", "tipo", "evidencia", "explicacao"]


def test_todos_os_casos_tem_os_campos():
    for lista in questoes.BANCO.values():
        for item in lista:
            for campo in CAMPOS:
                assert campo in item, (item["aluno"], campo)
            assert item["tipo"] in questoes.TIPOS_SITUACAO
            assert 1 <= item["complexidade"] <= 5


def test_banco_tem_casos_legitimos_que_parecem_suspeitos():
    tipos = [c["tipo"] for lista in questoes.BANCO.values() for c in lista]
    assert "legitimo_suspeito" in tipos
    assert "ia_disfarcada" in tipos


def test_sortear_casos_nao_repete_e_varia():
    a = questoes.sortear_casos("medio", 10, random.Random(1))
    b = questoes.sortear_casos("medio", 10, random.Random(2))
    assert len({c["aluno"] for c in a}) == 10
    assert [c["aluno"] for c in a] != [c["aluno"] for c in b]


def test_sortear_mais_que_o_disponivel():
    assert len(questoes.sortear_casos("facil", 50)) == len(questoes.CASOS_FACEIS)
