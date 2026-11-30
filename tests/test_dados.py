from src import dados


def test_recorde_ida_e_volta(tmp_path):
    arquivo = str(tmp_path / "recorde.txt")
    assert dados.carregar_recorde(arquivo) == 0
    dados.salvar_recorde(arquivo, 42)
    assert dados.carregar_recorde(arquivo) == 42


def test_ranking_ordenado_e_ignora_linhas_invalidas(tmp_path):
    arquivo = str(tmp_path / "ranking.txt")
    dados.registrar_no_ranking(arquivo, 50, "Fácil", 80, "vitoria")
    dados.registrar_no_ranking(arquivo, 120, "Difícil", 60, "vitoria")
    with open(arquivo, "a", encoding="utf-8") as f:
        f.write("lixo\nx;y;z;w\n")
    ranking = dados.carregar_ranking(arquivo)
    assert [r["pontos"] for r in ranking] == [120, 50]


def test_historico_de_casos_ida_e_volta(tmp_path):
    arquivo = str(tmp_path / "hist.txt")
    casos = [
        {"aluno": "Ana", "decisao": "Aceitou", "resultado": "Correto", "pontos": 10, "suspeita": 12},
        {"aluno": "Bruno", "decisao": "Investigou", "resultado": "Erro", "pontos": -15, "suspeita": None},
    ]
    dados.salvar_historico_casos(arquivo, casos)
    assert dados.carregar_historico_casos(arquivo) == casos


def test_arquivos_inexistentes_nao_quebram(tmp_path):
    assert dados.carregar_ranking(str(tmp_path / "nao.txt")) == []
    assert dados.carregar_historico_casos(str(tmp_path / "nao.txt")) == []
