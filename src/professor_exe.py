import pygame
from src import regras, telas

TECLAS_CORRECAO = {
    pygame.K_d: "detector",
    pygame.K_e: "evidencia",
    pygame.K_a: "aceitar",
    pygame.K_i: "investigar",
}


def novo_jogo():
    return {"tela": "menu", "estado": None}


def iniciar_partida(jogo):
    jogo["estado"] = regras.criar_estado_inicial()
    jogo["tela"] = "correcao"


def executar_acao(jogo, acao):
    estado = jogo["estado"]
    if acao == "detector":
        regras.consultar_detector(estado)
    elif acao == "evidencia":
        regras.buscar_evidencia(estado)
    elif acao == "aceitar":
        regras.decidir(estado, "aceitar")
        jogo["tela"] = "resultado"
    elif acao == "investigar":
        regras.decidir(estado, "investigar")
        jogo["tela"] = "resultado"


def continuar(jogo):
    estado = jogo["estado"]
    if jogo["tela"] == "resultado":
        jogo["tela"] = regras.avancar(estado)
    elif jogo["tela"] == "fim_dia":
        regras.iniciar_dia(estado, estado["dia"] + 1)
        jogo["tela"] = "correcao"


def tratar_clique(jogo, pos):
    tela_atual = jogo["tela"]

    if tela_atual == "menu":
        if telas.clicou(telas.BOTOES_MENU["jogar"], pos):
            iniciar_partida(jogo)
        elif telas.clicou(telas.BOTOES_MENU["instrucoes"], pos):
            jogo["tela"] = "instrucoes"
        elif telas.clicou(telas.BOTOES_MENU["sair"], pos):
            return False

    elif tela_atual == "instrucoes":
        if telas.clicou(telas.BOTAO_VOLTAR, pos):
            jogo["tela"] = "menu"

    elif tela_atual == "correcao":
        for acao in telas.BOTOES_CORRECAO:
            if telas.clicou(telas.BOTOES_CORRECAO[acao], pos):
                executar_acao(jogo, acao)
                break

    elif tela_atual == "resultado":
        if telas.clicou(telas.BOTAO_CONTINUAR, pos):
            continuar(jogo)

    elif tela_atual == "fim_dia":
        if telas.clicou(telas.BOTAO_PROXIMO_DIA, pos):
            continuar(jogo)

    elif tela_atual == "fim_jogo":
        if telas.clicou(telas.BOTOES_FIM["novamente"], pos):
            iniciar_partida(jogo)
        elif telas.clicou(telas.BOTOES_FIM["menu"], pos):
            jogo["tela"] = "menu"

    return True


def tratar_tecla(jogo, tecla):
    tela_atual = jogo["tela"]

    if tela_atual == "correcao" and tecla in TECLAS_CORRECAO:
        executar_acao(jogo, TECLAS_CORRECAO[tecla])
    elif tela_atual in ("resultado", "fim_dia"):
        if tecla == pygame.K_RETURN or tecla == pygame.K_SPACE:
            continuar(jogo)


def desenhar(tela, fontes, jogo, mouse):
    tela_atual = jogo["tela"]
    estado = jogo["estado"]

    if tela_atual == "menu":
        telas.desenhar_menu(tela, fontes, mouse)
    elif tela_atual == "instrucoes":
        telas.desenhar_instrucoes(tela, fontes, mouse)
    elif tela_atual == "correcao":
        telas.desenhar_correcao(tela, fontes, estado, mouse)
    elif tela_atual == "resultado":
        telas.desenhar_resultado(tela, fontes, estado, mouse)
    elif tela_atual == "fim_dia":
        telas.desenhar_fim_dia(tela, fontes, estado, mouse)
    elif tela_atual == "fim_jogo":
        telas.desenhar_fim_jogo(tela, fontes, estado, mouse)


def executar():
    pygame.init()
    tela = pygame.display.set_mode((telas.LARGURA, telas.ALTURA))
    pygame.display.set_caption("Professor.exe")
    relogio = pygame.time.Clock()
    fontes = telas.criar_fontes()
    jogo = novo_jogo()

    rodando = True
    while rodando:
        mouse = pygame.mouse.get_pos()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    if jogo["tela"] == "menu":
                        rodando = False
                    else:
                        jogo["tela"] = "menu"
                else:
                    tratar_tecla(jogo, evento.key)
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if tratar_clique(jogo, evento.pos) is False:
                    rodando = False

        desenhar(tela, fontes, jogo, mouse)
        pygame.display.flip()
        relogio.tick(60)

    pygame.quit()
