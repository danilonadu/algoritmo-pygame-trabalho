import pygame
from src import regras

LARGURA = 960
ALTURA = 640

COR_FUNDO = (15, 20, 30)
COR_PAINEL = (28, 36, 52)
COR_PAPEL = (242, 237, 222)
COR_TEXTO = (230, 235, 245)
COR_TEXTO_CLARO = (150, 160, 180)
COR_TEXTO_ESCURO = (35, 35, 45)
COR_DESTAQUE = (0, 210, 175)
COR_VERDE = (60, 190, 100)
COR_AMARELO = (240, 190, 50)
COR_VERMELHO = (220, 70, 70)
COR_BOTAO = (40, 70, 110)
COR_BOTAO_HOVER = (65, 105, 155)
COR_BOTAO_OFF = (55, 58, 68)


def criar_fontes():
    return {
        "titulo": pygame.font.SysFont("arial", 64, bold=True),
        "grande": pygame.font.SysFont("arial", 34, bold=True),
        "media": pygame.font.SysFont("arial", 26),
        "negrito": pygame.font.SysFont("arial", 24, bold=True),
        "normal": pygame.font.SysFont("arial", 22),
        "pequena": pygame.font.SysFont("arial", 18),
        "botao": pygame.font.SysFont("arial", 20, bold=True),
    }


def criar_botao(texto, x, y, largura, altura, cor=COR_BOTAO):
    return {"texto": texto, "rect": pygame.Rect(x, y, largura, altura), "cor": cor}


def clicou(botao, pos):
    return botao["rect"].collidepoint(pos)


def desenhar_botao(tela, fontes, botao, mouse, ativo=True):
    if not ativo:
        cor = COR_BOTAO_OFF
        cor_texto = COR_TEXTO_CLARO
    elif botao["rect"].collidepoint(mouse):
        cor = COR_BOTAO_HOVER
        cor_texto = COR_TEXTO
    else:
        cor = botao["cor"]
        cor_texto = COR_TEXTO
    pygame.draw.rect(tela, cor, botao["rect"], border_radius=10)
    if ativo:
        cor_borda = COR_DESTAQUE
    else:
        cor_borda = COR_BOTAO_OFF
    pygame.draw.rect(tela, cor_borda, botao["rect"], 2, border_radius=10)
    imagem = fontes["botao"].render(botao["texto"], True, cor_texto)
    tela.blit(imagem, imagem.get_rect(center=botao["rect"].center))


BOTOES_MENU = {
    "jogar": criar_botao("Jogar", 340, 300, 280, 60),
    "instrucoes": criar_botao("Como jogar", 340, 380, 280, 60),
    "sair": criar_botao("Sair", 340, 460, 280, 60, (110, 45, 45)),
}
BOTAO_VOLTAR = criar_botao("Voltar", 340, 575, 280, 50)
BOTOES_CORRECAO = {
    "detector": criar_botao("Consultar detector", 30, 530, 215, 60),
    "evidencia": criar_botao("Buscar evidência (-1)", 260, 530, 215, 60),
    "aceitar": criar_botao("Aceitar avaliação", 490, 530, 215, 60, (35, 100, 60)),
    "investigar": criar_botao("Investigar", 720, 530, 215, 60, (130, 50, 50)),
}
BOTAO_CONTINUAR = criar_botao("Continuar", 380, 545, 200, 55)
BOTAO_PROXIMO_DIA = criar_botao("Próximo dia", 380, 545, 200, 55)
BOTOES_FIM = {
    "novamente": criar_botao("Jogar novamente", 270, 545, 200, 55),
    "menu": criar_botao("Menu", 490, 545, 200, 55),
}


def quebrar_texto(texto, fonte, largura_max):
    palavras = texto.split(" ")
    linhas = []
    linha = ""
    for palavra in palavras:
        teste = linha + palavra + " "
        if fonte.size(teste)[0] <= largura_max:
            linha = teste
        else:
            if linha != "":
                linhas.append(linha)
            linha = palavra + " "
    if linha != "":
        linhas.append(linha)
    return linhas


def desenhar_texto(tela, texto, fonte, cor, x, y, centralizar=False):
    imagem = fonte.render(texto, True, cor)
    retangulo = imagem.get_rect()
    if centralizar:
        retangulo.midtop = (x, y)
    else:
        retangulo.topleft = (x, y)
    tela.blit(imagem, retangulo)


def desenhar_paragrafo(tela, texto, fonte, cor, x, y, largura):
    for linha in quebrar_texto(texto, fonte, largura):
        desenhar_texto(tela, linha, fonte, cor, x, y)
        y += fonte.get_linesize() + 2
    return y


def cor_do_detector(valor):
    if valor < 35:
        return COR_VERDE
    elif valor < 70:
        return COR_AMARELO
    return COR_VERMELHO


def cor_da_reputacao(valor):
    if valor > 60:
        return COR_VERDE
    elif valor > 30:
        return COR_AMARELO
    return COR_VERMELHO


def desenhar_menu(tela, fontes, mouse):
    tela.fill(COR_FUNDO)
    if (pygame.time.get_ticks() // 500) % 2 == 0:
        cursor = "_"
    else:
        cursor = " "
    desenhar_texto(tela, "PROFESSOR.EXE" + cursor, fontes["titulo"],
                   COR_DESTAQUE, LARGURA // 2, 90, True)
    desenhar_texto(tela, "Corrija provas. Investigue. Decida com justiça.",
                   fontes["media"], COR_TEXTO, LARGURA // 2, 185, True)
    desenhar_texto(tela, "Nem todo texto bem escrito foi feito por IA...",
                   fontes["normal"], COR_TEXTO_CLARO, LARGURA // 2, 225, True)
    for chave in BOTOES_MENU:
        desenhar_botao(tela, fontes, BOTOES_MENU[chave], mouse)
    desenhar_texto(tela, "ESC para sair", fontes["pequena"],
                   COR_TEXTO_CLARO, LARGURA // 2, 600, True)


def desenhar_instrucoes(tela, fontes, mouse):
    tela.fill(COR_FUNDO)
    desenhar_texto(tela, "Como jogar", fontes["grande"], COR_DESTAQUE,
                   LARGURA // 2, 25, True)
    linhas = [
        "Você é um professor que corrige provas e precisa descobrir se algum aluno usou IA.",
        "",
        "1. Leia a pergunta e a resposta do aluno.",
        "2. 'Consultar detector' mostra a chance de ter sido IA... mas ele pode ERRAR!",
        "3. 'Buscar evidência' investiga o histórico do aluno. Gasta 1 recurso (são poucos).",
        "4. Decida: 'Aceitar avaliação' ou 'Investigar'.",
        "",
        "Decisão correta: +pontos e +reputação (bônus se você olhou as evidências).",
        "Acusação injusta: perde muitos pontos e reputação.",
        "Irregularidade ignorada: perde pontos e reputação.",
        "Se a reputação chegar a zero, você é demitido(a).",
        "",
        "Atalhos: D detector | E evidência | A aceitar | I investigar | Enter continuar",
        "",
        "Lição do jogo: a IA é uma ferramenta, não um juiz. Decisões justas",
        "dependem de evidências e do olhar humano, nunca só de um número.",
    ]
    y = 80
    for linha in linhas:
        desenhar_texto(tela, linha, fontes["normal"], COR_TEXTO, 60, y)
        y += 29
    desenhar_botao(tela, fontes, BOTAO_VOLTAR, mouse)


def desenhar_barra_status(tela, fontes, estado):
    pygame.draw.rect(tela, COR_PAINEL, (0, 0, LARGURA, 60))
    texto = "Dia {}/{}  -  Avaliação {}/{}".format(
        estado["dia"], regras.TOTAL_DIAS,
        estado["indice"] + 1, len(estado["avaliacoes"]))
    desenhar_texto(tela, texto, fontes["negrito"], COR_DESTAQUE, 20, 17)
    desenhar_texto(tela, "Pontos: {}".format(estado["pontos"]),
                   fontes["negrito"], COR_TEXTO, 400, 17)
    desenhar_texto(tela, "Reputação:", fontes["normal"], COR_TEXTO, 535, 19)
    pygame.draw.rect(tela, COR_BOTAO_OFF, (650, 20, 140, 20), border_radius=6)
    largura = int(140 * estado["reputacao"] / regras.REPUTACAO_MAXIMA)
    pygame.draw.rect(tela, cor_da_reputacao(estado["reputacao"]),
                     (650, 20, largura, 20), border_radius=6)
    desenhar_texto(tela, "Recursos: {}".format(estado["recursos"]),
                   fontes["negrito"], COR_AMARELO, 810, 17)


def desenhar_correcao(tela, fontes, estado, mouse):
    tela.fill(COR_FUNDO)
    desenhar_barra_status(tela, fontes, estado)
    avaliacao = regras.avaliacao_atual(estado)

    pygame.draw.rect(tela, COR_PAPEL, (30, 80, 590, 400), border_radius=10)
    x = 55
    y = 98
    desenhar_texto(tela, "Aluno: " + avaliacao["aluno"], fontes["grande"],
                   COR_TEXTO_ESCURO, x, y)
    y += 55
    desenhar_texto(tela, "Pergunta:", fontes["negrito"], (90, 90, 110), x, y)
    y += 30
    y = desenhar_paragrafo(tela, avaliacao["pergunta"], fontes["normal"],
                           COR_TEXTO_ESCURO, x, y, 540)
    y += 18
    desenhar_texto(tela, "Resposta do aluno:", fontes["negrito"], (90, 90, 110), x, y)
    y += 30
    desenhar_paragrafo(tela, avaliacao["resposta"], fontes["normal"],
                       COR_TEXTO_ESCURO, x, y, 540)

    pygame.draw.rect(tela, COR_PAINEL, (640, 80, 290, 190), border_radius=10)
    desenhar_texto(tela, "Detector de IA", fontes["negrito"], COR_DESTAQUE, 660, 92)
    if estado["detector_usado"]:
        valor = avaliacao["detector"]
        cor = cor_do_detector(valor)
        desenhar_texto(tela, "{}%".format(valor), fontes["titulo"], cor, 660, 122)
        desenhar_texto(tela, regras.classificar_detector(valor),
                       fontes["normal"], cor, 660, 195)
        pygame.draw.rect(tela, COR_BOTAO_OFF, (660, 228, 250, 12), border_radius=5)
        pygame.draw.rect(tela, cor, (660, 228, int(250 * valor / 100), 12),
                         border_radius=5)
        desenhar_texto(tela, "Atenção: o detector pode errar!",
                       fontes["pequena"], COR_AMARELO, 660, 246)
    else:
        desenhar_paragrafo(tela, "Clique em 'Consultar detector' para ver a análise.",
                           fontes["normal"], COR_TEXTO_CLARO, 660, 130, 250)

    pygame.draw.rect(tela, COR_PAINEL, (640, 285, 290, 195), border_radius=10)
    desenhar_texto(tela, "Evidências", fontes["negrito"], COR_DESTAQUE, 660, 297)
    if estado["evidencia_vista"]:
        desenhar_paragrafo(tela, avaliacao["evidencia"], fontes["pequena"],
                           COR_TEXTO, 660, 332, 250)
    else:
        desenhar_paragrafo(tela, "Gaste 1 recurso para investigar o histórico do aluno.",
                           fontes["normal"], COR_TEXTO_CLARO, 660, 332, 250)

    if estado["aviso"] != "":
        desenhar_texto(tela, estado["aviso"], fontes["normal"], COR_AMARELO, 30, 492)

    botoes = BOTOES_CORRECAO
    pode_evidencia = estado["recursos"] > 0 and not estado["evidencia_vista"]
    desenhar_botao(tela, fontes, botoes["detector"], mouse, not estado["detector_usado"])
    desenhar_botao(tela, fontes, botoes["evidencia"], mouse, pode_evidencia)
    desenhar_botao(tela, fontes, botoes["aceitar"], mouse)
    desenhar_botao(tela, fontes, botoes["investigar"], mouse)
    desenhar_texto(tela, "Atalhos: D detector | E evidência | A aceitar | I investigar | ESC menu",
                   fontes["pequena"], COR_TEXTO_CLARO, LARGURA // 2, 604, True)


def desenhar_resultado(tela, fontes, estado, mouse):
    tela.fill(COR_FUNDO)
    desenhar_barra_status(tela, fontes, estado)
    r = estado["resultado"]
    if r["correto"]:
        cor = COR_VERDE
    else:
        cor = COR_VERMELHO

    pygame.draw.rect(tela, COR_PAINEL, (80, 90, 800, 430), border_radius=12)
    desenhar_texto(tela, r["titulo"], fontes["grande"], cor, LARGURA // 2, 110, True)

    if r["usou_ia"]:
        verdade = "A verdade: o aluno USOU IA."
    else:
        verdade = "A verdade: o aluno NÃO usou IA."
    desenhar_texto(tela, verdade, fontes["media"], COR_TEXTO, LARGURA // 2, 170, True)

    if r["detector_acertou"]:
        detector = "O detector acertou desta vez."
    else:
        detector = "O detector ERROU nesta avaliação!"
    desenhar_texto(tela, detector, fontes["normal"], COR_AMARELO, LARGURA // 2, 210, True)

    variacao = "Pontos: {:+d}      Reputação: {:+d}".format(r["pontos"], r["reputacao"])
    desenhar_texto(tela, variacao, fontes["negrito"], cor, LARGURA // 2, 255, True)
    if r["bonus"] > 0:
        desenhar_texto(tela, "(inclui +{} por decidir com base em evidências)".format(r["bonus"]),
                       fontes["pequena"], COR_DESTAQUE, LARGURA // 2, 290, True)

    desenhar_paragrafo(tela, r["explicacao"], fontes["normal"], COR_TEXTO,
                       120, 340, 720)
    desenhar_botao(tela, fontes, BOTAO_CONTINUAR, mouse)


def desenhar_fim_dia(tela, fontes, estado, mouse):
    tela.fill(COR_FUNDO)
    desenhar_texto(tela, "Fim do dia {}".format(estado["dia"]), fontes["grande"],
                   COR_DESTAQUE, LARGURA // 2, 90, True)
    desenhar_texto(tela, "Pontos: {}".format(estado["pontos"]), fontes["media"],
                   COR_TEXTO, LARGURA // 2, 170, True)
    desenhar_texto(tela, "Reputação: {}".format(estado["reputacao"]), fontes["media"],
                   cor_da_reputacao(estado["reputacao"]), LARGURA // 2, 210, True)
    desenhar_texto(tela, "Decisões corretas: {}   Erros: {}".format(
        estado["acertos"], estado["erros"]), fontes["media"], COR_TEXTO,
        LARGURA // 2, 250, True)
    desenhar_paragrafo(tela,
                       "No próximo dia o detector ficará mais confuso e você terá "
                       "MENOS recursos de investigação. Escolha bem onde usá-los!",
                       fontes["normal"], COR_AMARELO, 180, 340, 600)
    desenhar_botao(tela, fontes, BOTAO_PROXIMO_DIA, mouse)


def desenhar_fim_jogo(tela, fontes, estado, mouse):
    tela.fill(COR_FUNDO)
    desenhar_texto(tela, "Fim de jogo", fontes["titulo"], COR_DESTAQUE,
                   LARGURA // 2, 70, True)
    desenhar_texto(tela, "Pontuação final: {}".format(estado["pontos"]),
                   fontes["grande"], COR_TEXTO, LARGURA // 2, 170, True)
    desenhar_texto(tela, "Reputação final: {}".format(estado["reputacao"]),
                   fontes["media"], cor_da_reputacao(estado["reputacao"]),
                   LARGURA // 2, 225, True)
    desenhar_texto(tela, "Decisões corretas: {}   Erros: {}".format(
        estado["acertos"], estado["erros"]), fontes["media"], COR_TEXTO,
        LARGURA // 2, 265, True)
    desenhar_paragrafo(tela, regras.classificar_professor(estado), fontes["grande"],
                       COR_AMARELO, 140, 340, 680)
    desenhar_paragrafo(tela,
                       "Lembre-se: o detector é só uma pista. Quem decide é o professor.",
                       fontes["normal"], COR_TEXTO_CLARO, 140, 450, 680)
    desenhar_botao(tela, fontes, BOTOES_FIM["novamente"], mouse)
    desenhar_botao(tela, fontes, BOTOES_FIM["menu"], mouse)
