"""Controlador do Professor.exe: eventos, navegação entre telas e loop principal."""
import pygame

from src import regras, telas, dados, interface
from src.config import CAMINHO_RECORDE, CAMINHO_RANKING, CAMINHO_HISTORICO

TECLAS_CORRECAO = {
    pygame.K_d: "detector",
    pygame.K_e: "evidencia",
    pygame.K_a: "aceitar",
    pygame.K_i: "investigar",
}
TECLAS_DIFICULDADE = {pygame.K_1: "facil", pygame.K_2: "medio", pygame.K_3: "dificil"}


def novo_jogo():
    """Estado geral do programa (tela atual, partida, histórico exibido)."""
    return {
        "tela": "menu",
        "tela_anterior": "menu",
        "estado": None,
        "pagina": 0,
        "casos_exibidos": [],
        "recorde": dados.carregar_recorde(CAMINHO_RECORDE),
        "salvo": False,
    }


def iniciar_partida(jogo, dificuldade):
    """Começa uma partida nova no nível escolhido."""
    jogo["estado"] = regras.criar_estado_inicial(dificuldade)
    jogo["salvo"] = False
    jogo["tela"] = "correcao"


def abrir_historico(jogo):
    """Abre o histórico: da partida atual (se houver) ou o último salvo em arquivo."""
    jogo["tela_anterior"] = jogo["tela"]
    if jogo["estado"] is not None and jogo["tela"] != "menu":
        jogo["casos_exibidos"] = jogo["estado"]["historico_casos"]
    else:
        jogo["casos_exibidos"] = dados.carregar_historico_casos(CAMINHO_HISTORICO)
    jogo["pagina"] = 0
    jogo["tela"] = "historico"


def finalizar_partida(jogo):
    """Salva recorde, ranking e histórico de casos (uma única vez por partida)."""
    if jogo["salvo"]:
        return
    estado = jogo["estado"]
    resultado, _ = regras.resultado_final(estado)
    if estado["pontos"] > jogo["recorde"]:
        jogo["recorde"] = estado["pontos"]
        dados.salvar_recorde(CAMINHO_RECORDE, jogo["recorde"])
    dados.registrar_no_ranking(CAMINHO_RANKING, estado["pontos"],
                               regras.DIFICULDADES[estado["dificuldade"]]["nome"],
                               estado["reputacao"], resultado)
    dados.salvar_historico_casos(CAMINHO_HISTORICO, estado["historico_casos"])
    jogo["salvo"] = True


def executar_acao(jogo, acao):
    """Executa uma ação da tela de correção."""
    estado = jogo["estado"]
    if acao == "detector":
        regras.consultar_detector(estado)
    elif acao == "evidencia":
        regras.buscar_evidencia(estado)
    elif acao in ("aceitar", "investigar"):
        regras.decidir(estado, acao)
        jogo["tela"] = "resultado"


def continuar(jogo):
    """Avança depois do resultado de um caso ou do fim de um dia."""
    estado = jogo["estado"]
    if jogo["tela"] == "resultado":
        jogo["tela"] = regras.avancar(estado)
        if jogo["tela"] == "fim_jogo":
            finalizar_partida(jogo)
    elif jogo["tela"] == "fim_dia":
        regras.iniciar_dia(estado, estado["dia"] + 1)
        jogo["tela"] = "correcao"


def mudar_pagina(jogo, passo):
    """Troca a página da tabela de histórico, respeitando os limites."""
    ultima = telas.total_paginas(jogo["casos_exibidos"]) - 1
    jogo["pagina"] = max(0, min(ultima, jogo["pagina"] + passo))


def tratar_clique(jogo, pos):
    """Trata o clique do mouse conforme a tela. Retorna False para encerrar o jogo."""
    tela_atual = jogo["tela"]
    clicou = telas.clicou

    if tela_atual == "menu":
        if clicou(telas.BOTOES_MENU["jogar"], pos):
            jogo["tela"] = "dificuldade"
        elif clicou(telas.BOTOES_MENU["historico"], pos):
            abrir_historico(jogo)
        elif clicou(telas.BOTOES_MENU["ranking"], pos):
            jogo["tela"] = "ranking"
        elif clicou(telas.BOTOES_MENU["instrucoes"], pos):
            jogo["tela"] = "instrucoes"
        elif clicou(telas.BOTOES_MENU["sair"], pos):
            return False

    elif tela_atual in ("instrucoes", "dificuldade", "ranking"):
        if clicou(telas.BOTAO_VOLTAR, pos):
            jogo["tela"] = "menu"
        elif tela_atual == "dificuldade":
            for chave, botao in telas.BOTOES_DIFICULDADE.items():
                if clicou(botao, pos):
                    iniciar_partida(jogo, chave)

    elif tela_atual == "correcao":
        for acao, botao in telas.BOTOES_CORRECAO.items():
            if clicou(botao, pos):
                executar_acao(jogo, acao)
                break

    elif tela_atual == "resultado":
        if clicou(telas.BOTAO_CONTINUAR, pos):
            continuar(jogo)

    elif tela_atual == "fim_dia":
        if clicou(telas.BOTAO_PROXIMO_DIA, pos):
            continuar(jogo)

    elif tela_atual == "historico":
        if clicou(telas.BOTAO_VOLTAR_LISTA, pos):
            jogo["tela"] = jogo["tela_anterior"]
        elif clicou(telas.BOTOES_PAGINA["anterior"], pos):
            mudar_pagina(jogo, -1)
        elif clicou(telas.BOTOES_PAGINA["proxima"], pos):
            mudar_pagina(jogo, 1)

    elif tela_atual == "fim_jogo":
        if clicou(telas.BOTOES_FIM["novamente"], pos):
            jogo["tela"] = "dificuldade"
        elif clicou(telas.BOTOES_FIM["historico"], pos):
            abrir_historico(jogo)
        elif clicou(telas.BOTOES_FIM["menu"], pos):
            jogo["tela"] = "menu"

    return True


def tratar_tecla(jogo, tecla):
    """Trata atalhos de teclado."""
    tela_atual = jogo["tela"]
    if tela_atual == "correcao":
        if tecla in TECLAS_CORRECAO:
            executar_acao(jogo, TECLAS_CORRECAO[tecla])
        elif tecla == pygame.K_h:
            abrir_historico(jogo)
    elif tela_atual == "dificuldade" and tecla in TECLAS_DIFICULDADE:
        iniciar_partida(jogo, TECLAS_DIFICULDADE[tecla])
    elif tela_atual in ("resultado", "fim_dia"):
        if tecla in (pygame.K_RETURN, pygame.K_SPACE):
            continuar(jogo)
    elif tela_atual == "historico":
        if tecla == pygame.K_LEFT:
            mudar_pagina(jogo, -1)
        elif tecla == pygame.K_RIGHT:
            mudar_pagina(jogo, 1)


def tratar_escape(jogo):
    """ESC: sai no menu; no histórico volta; nas demais telas vai ao menu. Retorna False para sair."""
    if jogo["tela"] == "menu":
        return False
    if jogo["tela"] == "historico":
        jogo["tela"] = jogo["tela_anterior"]
    else:
        jogo["tela"] = "menu"
    return True


def desenhar(tela, fontes, jogo, mouse):
    """Desenha a tela atual."""
    tela_atual = jogo["tela"]
    estado = jogo["estado"]
    if tela_atual == "menu":
        telas.desenhar_menu(tela, fontes, mouse)
    elif tela_atual == "instrucoes":
        telas.desenhar_instrucoes(tela, fontes, mouse)
    elif tela_atual == "dificuldade":
        telas.desenhar_dificuldade(tela, fontes, mouse)
    elif tela_atual == "ranking":
        telas.desenhar_ranking(tela, fontes, dados.carregar_ranking(CAMINHO_RANKING),
                               jogo["recorde"], mouse)
    elif tela_atual == "correcao":
        telas.desenhar_correcao(tela, fontes, estado, mouse)
    elif tela_atual == "resultado":
        telas.desenhar_resultado(tela, fontes, estado, mouse)
    elif tela_atual == "fim_dia":
        telas.desenhar_fim_dia(tela, fontes, estado, mouse)
    elif tela_atual == "historico":
        titulo = "Histórico de casos analisados"
        if jogo["estado"] is None or jogo["tela_anterior"] == "menu":
            titulo = "Histórico da última partida"
        telas.desenhar_historico(tela, fontes, jogo["casos_exibidos"], jogo["pagina"], mouse, titulo)
    elif tela_atual == "fim_jogo":
        telas.desenhar_fim_jogo(tela, fontes, estado, mouse, jogo["recorde"])


def executar():
    """Abre a janela e roda o loop principal do jogo."""
    pygame.init()
    tela = pygame.display.set_mode((interface.LARGURA, interface.ALTURA))
    pygame.display.set_caption("Professor.exe")
    relogio = pygame.time.Clock()
    fontes = interface.criar_fontes()
    jogo = novo_jogo()

    rodando = True
    while rodando:
        mouse = pygame.mouse.get_pos()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = tratar_escape(jogo)
                else:
                    tratar_tecla(jogo, evento.key)
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if tratar_clique(jogo, evento.pos) is False:
                    rodando = False

        desenhar(tela, fontes, jogo, mouse)
        pygame.display.flip()
        relogio.tick(60)

    pygame.quit()
