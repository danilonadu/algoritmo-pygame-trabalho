def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)

    except FileNotFoundError:
        return 0

# ---------------------------------------------------------------- ranking
def carregar_ranking(caminho_arquivo, limite=5):
    """Lê o ranking (linhas 'pontos;dificuldade;reputacao;resultado') ordenado.

    Linhas inválidas são ignoradas. Retorna uma lista de dicionários.
    """
    ranking = []
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(";")
                if len(partes) != 4:
                    continue
                try:
                    ranking.append({
                        "pontos": int(partes[0]),
                        "dificuldade": partes[1],
                        "reputacao": int(partes[2]),
                        "resultado": partes[3],
                    })
                except ValueError:
                    continue
    except FileNotFoundError:
        return []
    ranking.sort(key=lambda item: item["pontos"], reverse=True)
    return ranking[:limite]


def registrar_no_ranking(caminho_arquivo, pontos, dificuldade, reputacao, resultado):
    """Acrescenta uma partida ao final do arquivo de ranking."""
    with open(caminho_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write("{};{};{};{}\n".format(pontos, dificuldade, reputacao, resultado))


# ---------------------------------------------------------------- histórico de casos
def salvar_historico_casos(caminho_arquivo, casos):
    """Salva os casos da última partida: 'aluno;decisao;resultado;pontos;suspeita'."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        for caso in casos:
            suspeita = caso["suspeita"] if caso["suspeita"] is not None else -1
            arquivo.write("{};{};{};{};{}\n".format(
                caso["aluno"], caso["decisao"], caso["resultado"], caso["pontos"], suspeita))


def carregar_historico_casos(caminho_arquivo):
    """Lê os casos salvos da última partida (lista vazia se não houver arquivo)."""
    casos = []
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(";")
                if len(partes) != 5:
                    continue
                try:
                    suspeita = int(partes[4])
                    casos.append({
                        "aluno": partes[0],
                        "decisao": partes[1],
                        "resultado": partes[2],
                        "pontos": int(partes[3]),
                        "suspeita": None if suspeita < 0 else suspeita,
                    })
                except ValueError:
                    continue
    except FileNotFoundError:
        return []
    return casos
