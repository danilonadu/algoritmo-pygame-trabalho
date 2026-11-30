"""Todas as telas do Professor.exe (somente desenho; a lógica fica em regras.py)."""
import pygame

from src import regras, questoes, historico, detector_ia
from src.interface import *  # noqa: F401,F403  (cores, painéis, botões, ícones)
from src.interface import (
    LARGURA, ALTURA, COR_TEXTO, COR_TEXTO_CLARO, COR_TEXTO_ESCURO, COR_DESTAQUE,
    COR_AZUL, COR_VERDE, COR_AMARELO, COR_LARANJA, COR_VERMELHO, COR_PAPEL,
    COR_PAINEL, COR_PAINEL_CLARO, COR_BORDA, COR_BOTAO_OFF,
)

CENTRO = LARGURA // 2

# ---------------------------------------------------------------- botões
BOTOES_MENU = {
    "jogar": criar_botao("Jogar", 400, 290, 300, 58, icone="play"),
    "historico": criar_botao("Último histórico", 400, 360, 300, 52, icone="prancheta"),
    "ranking": criar_botao("Ranking", 400, 424, 300, 52, icone="troféu"),
    "instrucoes": criar_botao("Como jogar", 400, 488, 300, 52, icone="livro"),
    "sair": criar_botao("Sair", 400, 552, 300, 52, (110, 45, 55), "x"),
}
BOTOES_DIFICULDADE = {
    "facil": criar_botao("Fácil", 70, 470, 290, 60, (35, 110, 70)),
    "medio": criar_botao("Médio", 405, 470, 290, 60, (150, 110, 30)),
    "dificil": criar_botao("Difícil", 740, 470, 290, 60, (140, 50, 55)),
}
BOTAO_VOLTAR = criar_botao("Voltar", 400, 620, 300, 50, icone="seta")
BOTOES_CORRECAO = {
    "detector": criar_botao("Detector (D)", 20, 600, 255, 56, icone="robo"),
    "evidencia": criar_botao("Evidência (E)", 295, 600, 255, 56, icone="lupa"),
    "aceitar": criar_botao("Aceitar (A)", 570, 600, 255, 56, (35, 105, 65), "check"),
    "investigar": criar_botao("Investigar (I)", 845, 600, 235, 56, (140, 50, 55), "alerta"),
}
BOTAO_CONTINUAR = criar_botao("Continuar", 450, 610, 200, 56, icone="seta_dir")
BOTAO_PROXIMO_DIA = criar_botao("Próximo dia", 450, 600, 200, 56, icone="seta_dir")
BOTOES_FIM = {
    "novamente": criar_botao("Jogar de novo", 120, 620, 260, 56, icone="play"),
    "historico": criar_botao("Ver histórico", 420, 620, 260, 56, icone="prancheta"),
    "menu": criar_botao("Menu", 720, 620, 260, 56),
}
BOTOES_PAGINA = {
    "anterior": criar_botao("Anterior", 60, 625, 180, 46),
    "proxima": criar_botao("Próxima", 860, 625, 180, 46),
}
BOTAO_VOLTAR_LISTA = criar_botao("Voltar", 450, 625, 200, 46, icone="seta")
LINHAS_POR_PAGINA = 6


def cor_da_suspeita(valor):
    """Verde, amarelo ou vermelho conforme o nível de suspeita."""
    if valor < detector_ia.LIMITE_MODERADA:
        return COR_VERDE
    if valor < detector_ia.LIMITE_ALTA:
        return COR_AMARELO
    return COR_VERMELHO


def cor_da_reputacao(valor):
    """Cor da barra de reputação."""
    if valor > 60:
        return COR_VERDE
    if valor > 30:
        return COR_AMARELO
    return COR_VERMELHO


def cor_da_dificuldade(chave):
    """Cor de cada nível de dificuldade."""
    return {"facil": COR_VERDE, "medio": COR_AMARELO, "dificil": COR_VERMELHO}[chave]


# ---------------------------------------------------------------- menu e instruções
def desenhar_menu(tela, fontes, mouse):
    """Tela inicial com o título e os botões do menu."""
    desenhar_fundo(tela)
    painel(tela, (CENTRO - 330, 40, 660, 215), COR_PAINEL, COR_BORDA)
    desenhar_icone(tela, "escudo", CENTRO - 285, 95, 56, COR_DESTAQUE)
    cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
    desenhar_texto(tela, "PROFESSOR.EXE" + cursor, fontes["titulo"], COR_DESTAQUE, CENTRO + 25, 60, "centro")
    desenhar_texto(tela, "Sistema acadêmico de integridade", fontes["media"], COR_TEXTO, CENTRO, 140, "centro")
    desenhar_texto(tela, "Corrija provas. Compare o histórico. Decida com justiça.",
                   fontes["normal"], COR_TEXTO_CLARO, CENTRO, 182, "centro")
    desenhar_texto(tela, "Nem todo texto bem escrito foi feito por IA...",
                   fontes["pequena"], COR_AMARELO, CENTRO, 218, "centro")
    for botao in BOTOES_MENU.values():
        desenhar_botao(tela, fontes, botao, mouse)
    desenhar_texto(tela, "ESC para sair", fontes["pequena"], COR_TEXTO_CLARO, CENTRO, 672, "centro")


def desenhar_instrucoes(tela, fontes, mouse):
    """Tela com as regras e controles do jogo."""
    desenhar_fundo(tela)
    desenhar_texto(tela, "Como jogar", fontes["grande"], COR_DESTAQUE, CENTRO, 24, "centro")
    painel(tela, (50, 80, 1000, 525))
    linhas = [
        ("Você é professor(a) e corrige provas em 2 dias, com 5 alunos por dia.", COR_TEXTO),
        ("1. Compare a nota atual com o histórico do aluno (gráfico de notas).", COR_TEXTO),
        ("2. O DETECTOR dá um nível de suspeita, não uma certeza. Ele tem poucas tentativas", COR_TEXTO),
        ("   por dia (menos que alunos!). Cada tentativa não usada vale pontos no fim do dia.", COR_TEXTO),
        ("3. 'Evidência' investiga o caso, mas gasta 1 recurso (diminuem a cada dia).", COR_TEXTO),
        ("4. Decida: 'Aceitar' a avaliação ou 'Investigar' o aluno.", COR_TEXTO),
        ("", COR_TEXTO),
        ("Acertar: +10 pontos, +5 reputação (bônus por evidência e por dificuldade).", COR_VERDE),
        ("Acusar um aluno honesto: -15 pontos e -20 reputação.", COR_VERMELHO),
        ("Deixar passar uso de IA: -10 pontos e -10 reputação.", COR_LARANJA),
        ("Reputação zerada = demissão. Pontuação mínima por nível = vitória.", COR_AMARELO),
        ("", COR_TEXTO),
        ("Atalhos: D detector | E evidência | A aceitar | I investigar | H histórico", COR_TEXTO_CLARO),
        ("Enter/Espaço continua | ESC volta ao menu", COR_TEXTO_CLARO),
        ("", COR_TEXTO),
        ("A IA é uma ferramenta, não um juiz: decisões justas dependem de evidências.", COR_DESTAQUE),
    ]
    y = 98
    for texto, cor in linhas:
        desenhar_texto(tela, texto, fontes["normal"], cor, 80, y)
        y += 30
    desenhar_botao(tela, fontes, BOTAO_VOLTAR, mouse)


def desenhar_dificuldade(tela, fontes, mouse):
    """Tela de escolha do nível de dificuldade."""
    desenhar_fundo(tela)
    desenhar_texto(tela, "Escolha a dificuldade", fontes["grande"], COR_DESTAQUE, CENTRO, 40, "centro")
    desenhar_texto(tela, "Cada nível muda os casos, as tentativas do detector e a pontuação mínima.",
                   fontes["normal"], COR_TEXTO_CLARO, CENTRO, 90, "centro")
    for i, chave in enumerate(regras.ORDEM_DIFICULDADES):
        info = regras.DIFICULDADES[chave]
        x = 70 + i * 335
        painel(tela, (x, 140, 290, 310))
        cor = cor_da_dificuldade(chave)
        pygame.draw.rect(tela, cor, (x, 140, 290, 8), border_top_left_radius=14, border_top_right_radius=14)
        desenhar_texto(tela, info["nome"], fontes["grande"], cor, x + 145, 162, "centro")
        desenhar_paragrafo(tela, info["descricao"], fontes["pequena"], COR_TEXTO, x + 20, 215, 250)
        desenhar_icone(tela, "robo", x + 36, 322, 24, COR_DESTAQUE)
        desenhar_texto(tela, "{} análises do detector/dia".format(info["tentativas"]),
                       fontes["pequena"], COR_TEXTO, x + 58, 313)
        desenhar_icone(tela, "estrela", x + 36, 360, 22, COR_AMARELO)
        desenhar_texto(tela, "Mínimo: {} pontos".format(info["minimo"]),
                       fontes["pequena"], COR_TEXTO, x + 58, 351)
        desenhar_icone(tela, "troféu", x + 36, 398, 22, COR_LARANJA)
        desenhar_texto(tela, "Bônus por acerto: +{}".format(info["bonus"]),
                       fontes["pequena"], COR_TEXTO, x + 58, 389)
        desenhar_botao(tela, fontes, BOTOES_DIFICULDADE[chave], mouse)
    desenhar_botao(tela, fontes, BOTAO_VOLTAR, mouse)


# ---------------------------------------------------------------- barra de status
def desenhar_barra_status(tela, fontes, estado):
    """Barra superior: dia, caso, pontos, reputação e contadores."""
    pygame.draw.rect(tela, COR_PAINEL, (0, 0, LARGURA, 66))
    pygame.draw.line(tela, COR_BORDA, (0, 66), (LARGURA, 66), 2)
    info = regras.DIFICULDADES[estado["dificuldade"]]
    desenhar_icone(tela, "livro", 32, 33, 26, COR_DESTAQUE)
    desenhar_texto(tela, "Dia {}/{}  ·  Caso {}/{}".format(
        estado["dia"], regras.TOTAL_DIAS, estado["indice"] + 1, len(estado["avaliacoes"])),
        fontes["negrito"], COR_TEXTO, 54, 8)
    etiqueta(tela, fontes, info["nome"], 54, 36, cor_da_dificuldade(estado["dificuldade"]), "mini")

    desenhar_icone(tela, "estrela", 262, 33, 24, COR_AMARELO)
    desenhar_texto(tela, "Pontos", fontes["mini"], COR_TEXTO_CLARO, 282, 10)
    desenhar_texto(tela, str(estado["pontos"]), fontes["negrito"], COR_TEXTO, 282, 28)

    desenhar_icone(tela, "escudo", 390, 33, 24, cor_da_reputacao(estado["reputacao"]))
    desenhar_texto(tela, "Reputação {}".format(estado["reputacao"]), fontes["mini"], COR_TEXTO_CLARO, 410, 10)
    barra(tela, (410, 34, 170, 16), estado["reputacao"], regras.REPUTACAO_MAXIMA,
          cor_da_reputacao(estado["reputacao"]))

    desenhar_icone(tela, "robo", 625, 33, 24, COR_DESTAQUE)
    desenhar_texto(tela, "Detector", fontes["mini"], COR_TEXTO_CLARO, 645, 10)
    pips(tela, 652, 42, info["tentativas"], estado["tentativas"], COR_DESTAQUE)

    desenhar_icone(tela, "lupa", 780, 33, 24, COR_AMARELO)
    desenhar_texto(tela, "Evidências", fontes["mini"], COR_TEXTO_CLARO, 800, 10)
    pips(tela, 807, 42, regras.recursos_do_dia(estado["dia"]), estado["recursos"], COR_AMARELO)

    desenhar_texto(tela, "Acertos {}  Erros {}".format(estado["acertos"], estado["erros"]),
                   fontes["pequena"], COR_TEXTO_CLARO, LARGURA - 20, 24, "dir")


# ---------------------------------------------------------------- correção
def _desenhar_prova(tela, fontes, caso):
    painel(tela, (20, 80, 600, 345), COR_PAPEL, (200, 192, 170))
    x, y = 45, 94
    avatar(tela, fontes, x + 20, y + 24, 22, caso["aluno"])
    desenhar_texto(tela, caso["aluno"], fontes["grande"], COR_TEXTO_ESCURO, x + 56, y + 2)
    larg = etiqueta(tela, fontes, "{}º período".format(caso["periodo"]), x + 58, y + 42, (170, 190, 230), "mini")
    etiqueta(tela, fontes, "Questão " + questoes.NOMES_DIFICULDADE_QUESTAO[caso["dificuldade"]].lower(),
             x + 58 + larg + 8, y + 42, (240, 215, 150), "mini")
    y += 82
    desenhar_texto(tela, "PERGUNTA", fontes["mini"], (110, 110, 130), x, y)
    y = desenhar_paragrafo(tela, caso["pergunta"], fontes["negrito"], COR_TEXTO_ESCURO, x, y + 16, 550) + 6
    desenhar_texto(tela, "RESPOSTA DO ALUNO", fontes["mini"], (110, 110, 130), x, y)
    desenhar_paragrafo(tela, caso["resposta"], fontes["normal"], COR_TEXTO_ESCURO, x, y + 16, 550, 2)
    # balão com a mensagem do aluno
    pygame.draw.rect(tela, (225, 232, 245), (35, 360, 570, 52), border_radius=10)
    desenhar_icone(tela, "pessoa", 56, 386, 22, (80, 100, 150))
    desenhar_paragrafo(tela, "\"{}\"".format(caso["mensagem"]), fontes["pequena"],
                       (50, 60, 90), 78, 368, 515, 0)


def _desenhar_evidencias(tela, fontes, estado, caso):
    rect = (20, 435, 600, 150)
    painel(tela, rect)
    cabecalho_painel(tela, fontes, rect, "Evidências", "lupa", COR_AMARELO)
    if estado["evidencia_vista"]:
        y = desenhar_paragrafo(tela, caso["evidencia"], fontes["pequena"], COR_TEXTO, 40, 474, 560, 1)
        desenhar_texto(tela, "Justificativa do aluno:", fontes["mini"], COR_TEXTO_CLARO, 40, y + 4)
        desenhar_paragrafo(tela, "\"{}\"".format(caso["justificativa"]), fontes["pequena"],
                           COR_TEXTO_CLARO, 40, y + 20, 560, 1)
    else:
        desenhar_paragrafo(tela, "Gaste 1 recurso para investigar o caso: histórico do documento, "
                           "conversa oral e contexto do aluno. Decidir com evidências dá bônus.",
                           fontes["normal"], COR_TEXTO_CLARO, 40, 480, 550)


def _desenhar_perfil(tela, fontes, caso):
    rect = (640, 80, 440, 215)
    painel(tela, rect)
    cabecalho_painel(tela, fontes, rect, "Perfil do aluno", "pessoa", COR_AZUL)
    resumo = historico.resumir_aluno(caso)
    x = 660
    linhas = [
        ("Média provas", "{:.0f}".format(resumo["media_provas"]), COR_AZUL),
        ("Média ativ.", "{:.0f}".format(resumo["media_atividades"]), COR_DESTAQUE),
        ("Nota atual", str(caso["nota_atual"]), COR_LARANJA),
        ("Diferença", "{:+.0f}".format(resumo["salto"]), cor_da_suspeita(max(0, resumo["salto"]) * 2)),
        ("Tendência", resumo["tendencia"], COR_TEXTO),
        ("Resposta", questoes.NIVEIS_RESPOSTA[caso["complexidade"]], COR_TEXTO),
    ]
    y = 118
    for rotulo, valor, cor in linhas:
        desenhar_texto(tela, rotulo, fontes["mini"], COR_TEXTO_CLARO, x, y)
        desenhar_texto(tela, valor, fontes["pequena"], cor, x + 100, y - 2)
        y += 27
    grafico_notas(tela, fontes, (858, 112, 212, 170), caso["provas"], caso["atividades"], caso["nota_atual"])
    desenhar_texto(tela, "P = provas  A = atividades", fontes["mini"], COR_TEXTO_CLARO, 660, 275)


def _desenhar_detector(tela, fontes, estado):
    rect = (640, 305, 440, 280)
    painel(tela, rect)
    cabecalho_painel(tela, fontes, rect, "Detector de IA", "robo", COR_DESTAQUE)
    info = regras.DIFICULDADES[estado["dificuldade"]]
    desenhar_texto(tela, "{}/{} análises".format(estado["tentativas"], info["tentativas"]),
                   fontes["pequena"], COR_AMARELO, 1060, 316, "dir")
    analise = estado["analise"]
    if analise is None:
        if estado["tentativas"] > 0:
            texto = ("Cada análise é limitada. Use onde houver dúvida: sobram pontos para "
                     "quem economiza tentativas.")
        else:
            texto = "Tentativas esgotadas hoje. Decida pelo histórico e pelas evidências."
        desenhar_paragrafo(tela, texto, fontes["normal"], COR_TEXTO_CLARO, 660, 355, 400)
        return
    valor = analise["pontuacao"]
    cor = cor_da_suspeita(valor)
    desenhar_texto(tela, "{}%".format(valor), fontes["numero"], cor, 660, 345)
    desenhar_texto(tela, analise["nivel"], fontes["negrito"], cor, 800, 352)
    desenhar_texto(tela, "nível de suspeita", fontes["mini"], COR_TEXTO_CLARO, 800, 380)
    barra_suspeita(tela, (660, 415, 400, 12), valor)
    y = 437
    for texto, pontos in analise["fatores"][:6]:
        desenhar_texto(tela, texto, fontes["mini"], COR_TEXTO, 660, y)
        cor_f = COR_VERMELHO if pontos > 0 else COR_VERDE
        desenhar_texto(tela, "{:+d}".format(pontos), fontes["mini"], cor_f, 1060, y, "dir")
        y += 18
    desenhar_icone(tela, "alerta", 668, 566, 14, COR_AMARELO)
    desenhar_texto(tela, analise["aviso"], fontes["mini"], COR_AMARELO, 684, 558)


def desenhar_correcao(tela, fontes, estado, mouse):
    """Tela principal: prova, perfil do aluno, detector e evidências."""
    desenhar_fundo(tela)
    desenhar_barra_status(tela, fontes, estado)
    caso = regras.avaliacao_atual(estado)
    _desenhar_prova(tela, fontes, caso)
    _desenhar_evidencias(tela, fontes, estado, caso)
    _desenhar_perfil(tela, fontes, caso)
    _desenhar_detector(tela, fontes, estado)

    if estado["aviso"] != "":
        desenhar_texto(tela, estado["aviso"], fontes["negrito"], COR_AMARELO, CENTRO, 575, "centro")
    botoes = BOTOES_CORRECAO
    desenhar_botao(tela, fontes, botoes["detector"], mouse, estado["tentativas"] > 0 or estado["analise"] is not None)
    desenhar_botao(tela, fontes, botoes["evidencia"], mouse, estado["recursos"] > 0 and not estado["evidencia_vista"])
    desenhar_botao(tela, fontes, botoes["aceitar"], mouse)
    desenhar_botao(tela, fontes, botoes["investigar"], mouse)
    desenhar_texto(tela, "H histórico  ·  ESC menu", fontes["mini"], COR_TEXTO_CLARO, CENTRO, 674, "centro")


# ---------------------------------------------------------------- resultado e dias
def desenhar_resultado(tela, fontes, estado, mouse):
    """Feedback depois da decisão."""
    desenhar_fundo(tela)
    desenhar_barra_status(tela, fontes, estado)
    r = estado["resultado"]
    caso = regras.avaliacao_atual(estado)
    cor = COR_VERDE if r["correto"] else COR_VERMELHO
    painel(tela, (50, 85, 1000, 505), COR_PAINEL, cor)
    desenhar_icone(tela, "check" if r["correto"] else "x", 100, 130, 40, cor)
    desenhar_texto(tela, r["titulo"], fontes["grande"], cor, CENTRO, 108, "centro")
    verdade = "Verdade: {} {}.".format(caso["aluno"], "USOU IA" if r["usou_ia"] else "NÃO usou IA")
    desenhar_texto(tela, verdade, fontes["media"], COR_TEXTO, CENTRO, 158, "centro")
    detector = "O detector acertou desta vez." if r["detector_acertou"] else "O detector ERRARIA neste caso!"
    desenhar_texto(tela, detector, fontes["pequena"], COR_AMARELO, CENTRO, 194, "centro")

    larg = etiqueta(tela, fontes, "Pontos {:+d}".format(r["pontos"]), CENTRO - 150, 224, cor, "normal")
    etiqueta(tela, fontes, "Reputação {:+d}".format(r["reputacao"]), CENTRO - 150 + larg + 14, 224, cor, "normal")
    if r["bonus"] > 0:
        desenhar_texto(tela, "(inclui +{} de bônus)".format(r["bonus"]), fontes["mini"],
                       COR_DESTAQUE, CENTRO, 262, "centro")

    pygame.draw.rect(tela, COR_PAINEL_CLARO, (80, 285, 940, 50), border_radius=10)
    desenhar_icone(tela, "pessoa", 104, 310, 24, COR_AZUL)
    desenhar_paragrafo(tela, "\"{}\"".format(r["reacao"]), fontes["normal"], COR_TEXTO, 128, 297, 870, 0)

    desenhar_texto(tela, "O que observar neste caso:", fontes["negrito"], COR_DESTAQUE, 85, 350)
    y = 382
    for linha in r["feedback"]:
        desenhar_icone(tela, "seta_dir", 92, y + 9, 10, COR_DESTAQUE)
        y = desenhar_paragrafo(tela, linha, fontes["pequena"], COR_TEXTO, 108, y, 900, 1) + 5
    desenhar_botao(tela, fontes, BOTAO_CONTINUAR, mouse)


def desenhar_fim_dia(tela, fontes, estado, mouse):
    """Resumo do dia antes de começar o próximo."""
    desenhar_fundo(tela)
    painel(tela, (200, 70, 700, 500))
    desenhar_texto(tela, "Fim do dia {}".format(estado["dia"]), fontes["grande"], COR_DESTAQUE, CENTRO, 95, "centro")
    cartoes = [("Pontos", str(estado["pontos"]), COR_AMARELO),
               ("Reputação", str(estado["reputacao"]), cor_da_reputacao(estado["reputacao"])),
               ("Acertos / Erros", "{} / {}".format(estado["acertos"], estado["erros"]), COR_TEXTO)]
    for i, (rotulo, valor, cor) in enumerate(cartoes):
        x = 230 + i * 215
        painel(tela, (x, 160, 195, 100), COR_PAINEL_CLARO, COR_BORDA, 12, False)
        desenhar_texto(tela, rotulo, fontes["pequena"], COR_TEXTO_CLARO, x + 97, 172, "centro")
        desenhar_texto(tela, valor, fontes["numero"], cor, x + 97, 196, "centro")
    desenhar_icone(tela, "robo", 260, 305, 26, COR_DESTAQUE)
    desenhar_texto(tela, "Tentativas do detector economizadas: {}  →  bônus de +{} pontos".format(
        estado["bonus_dia"] // regras.BONUS_TENTATIVA_ECONOMIZADA, estado["bonus_dia"]),
        fontes["normal"], COR_TEXTO, 285, 293)
    desenhar_paragrafo(tela, "No próximo dia você terá MENOS buscas de evidência. "
                       "As tentativas do detector voltam ao máximo do nível. Escolha bem onde usá-las!",
                       fontes["normal"], COR_AMARELO, 240, 370, 620)
    desenhar_botao(tela, fontes, BOTAO_PROXIMO_DIA, mouse)


def desenhar_fim_jogo(tela, fontes, estado, mouse, recorde=0):
    """Tela final de vitória ou derrota com a pontuação."""
    desenhar_fundo(tela)
    resultado, motivo = regras.resultado_final(estado)
    venceu = resultado == "vitoria"
    cor = COR_VERDE if venceu else COR_VERMELHO
    painel(tela, (150, 40, 800, 560), COR_PAINEL, cor)
    desenhar_icone(tela, "troféu" if venceu else "alerta", CENTRO, 95, 54, cor)
    desenhar_texto(tela, "VITÓRIA!" if venceu else "DERROTA", fontes["titulo"], cor, CENTRO, 125, "centro")
    desenhar_paragrafo(tela, motivo, fontes["normal"], COR_TEXTO, 200, 205, 700)
    cartoes = [("Pontuação final", str(estado["pontos"]), COR_AMARELO),
               ("Reputação", str(estado["reputacao"]), cor_da_reputacao(estado["reputacao"])),
               ("Acertos / Erros", "{} / {}".format(estado["acertos"], estado["erros"]), COR_TEXTO),
               ("Recorde", str(recorde), COR_DESTAQUE)]
    for i, (rotulo, valor, cor_c) in enumerate(cartoes):
        x = 180 + i * 190
        painel(tela, (x, 265, 175, 100), COR_PAINEL_CLARO, COR_BORDA, 12, False)
        desenhar_texto(tela, rotulo, fontes["pequena"], COR_TEXTO_CLARO, x + 87, 277, "centro")
        desenhar_texto(tela, valor, fontes["numero"], cor_c, x + 87, 304, "centro")
    desenhar_texto(tela, "Nível: {}  ·  Mínimo exigido: {} pontos".format(
        regras.DIFICULDADES[estado["dificuldade"]]["nome"],
        regras.DIFICULDADES[estado["dificuldade"]]["minimo"]),
        fontes["normal"], COR_TEXTO_CLARO, CENTRO, 385, "centro")
    desenhar_texto(tela, regras.classificar_professor(estado), fontes["negrito"], COR_AMARELO, CENTRO, 430, "centro")
    desenhar_paragrafo(tela, "Lembre-se: o detector é só uma pista. Quem decide é o professor.",
                       fontes["normal"], COR_TEXTO_CLARO, 200, 480, 700)
    for botao in BOTOES_FIM.values():
        desenhar_botao(tela, fontes, botao, mouse)


# ---------------------------------------------------------------- histórico e ranking
def total_paginas(casos):
    """Quantidade de páginas da tabela de histórico."""
    return max(1, (len(casos) + LINHAS_POR_PAGINA - 1) // LINHAS_POR_PAGINA)


def desenhar_historico(tela, fontes, casos, pagina, mouse, titulo="Histórico de casos analisados"):
    """Tabela paginada com os casos: aluno, decisão, suspeita, resultado e pontos."""
    desenhar_fundo(tela)
    desenhar_icone(tela, "prancheta", 70, 45, 34, COR_DESTAQUE)
    desenhar_texto(tela, titulo, fontes["grande"], COR_DESTAQUE, 100, 24)
    painel(tela, (50, 85, 1000, 520))
    colunas = [("#", 75), ("Aluno", 120), ("Decisão", 420), ("Detector", 580), ("Resultado", 770), ("Pontos", 1010)]
    for nome, x in colunas:
        alinhar = "dir" if nome == "Pontos" else "esq"
        desenhar_texto(tela, nome, fontes["pequena"], COR_TEXTO_CLARO, x, 100, alinhar)
    pygame.draw.line(tela, COR_BORDA, (65, 128), (1035, 128), 2)

    if len(casos) == 0:
        desenhar_texto(tela, "Nenhum caso registrado ainda.", fontes["media"], COR_TEXTO_CLARO, CENTRO, 300, "centro")
    inicio = pagina * LINHAS_POR_PAGINA
    y = 140
    for i, caso in enumerate(casos[inicio:inicio + LINHAS_POR_PAGINA]):
        if i % 2 == 0:
            pygame.draw.rect(tela, COR_PAINEL_CLARO, (60, y - 4, 980, 60), border_radius=8)
        certo = caso["resultado"] == "Correto"
        cor = COR_VERDE if certo else COR_VERMELHO
        desenhar_texto(tela, str(inicio + i + 1), fontes["negrito"], COR_TEXTO_CLARO, 75, y + 14)
        desenhar_texto(tela, caso["aluno"], fontes["negrito"], COR_TEXTO, 120, y + 14)
        desenhar_texto(tela, caso["decisao"], fontes["normal"], COR_TEXTO, 420, y + 15)
        if caso["suspeita"] is None:
            desenhar_texto(tela, "não consultado", fontes["pequena"], COR_TEXTO_CLARO, 580, y + 17)
        else:
            barra(tela, (580, y + 22, 100, 10), caso["suspeita"], 100, cor_da_suspeita(caso["suspeita"]))
            desenhar_texto(tela, "{}%".format(caso["suspeita"]), fontes["pequena"], COR_TEXTO, 690, y + 15)
        desenhar_icone(tela, "check" if certo else "x", 782, y + 25, 20, cor)
        desenhar_texto(tela, caso["resultado"], fontes["normal"], cor, 805, y + 15)
        desenhar_texto(tela, "{:+d}".format(caso["pontos"]), fontes["negrito"], cor, 1010, y + 14, "dir")
        y += 66

    paginas = total_paginas(casos)
    desenhar_texto(tela, "Página {}/{}".format(pagina + 1, paginas), fontes["pequena"], COR_TEXTO_CLARO, CENTRO, 585, "centro")
    desenhar_botao(tela, fontes, BOTAO_VOLTAR_LISTA, mouse)
    desenhar_botao(tela, fontes, BOTOES_PAGINA["anterior"], mouse, pagina > 0)
    desenhar_botao(tela, fontes, BOTOES_PAGINA["proxima"], mouse, pagina < paginas - 1)


def desenhar_ranking(tela, fontes, ranking, recorde, mouse):
    """Top 5 de partidas e recorde."""
    desenhar_fundo(tela)
    desenhar_icone(tela, "troféu", 380, 55, 40, COR_AMARELO)
    desenhar_texto(tela, "Ranking", fontes["grande"], COR_AMARELO, CENTRO, 32, "centro")
    desenhar_texto(tela, "Recorde: {} pontos".format(recorde), fontes["normal"], COR_TEXTO_CLARO, CENTRO, 85, "centro")
    painel(tela, (200, 125, 700, 440))
    if len(ranking) == 0:
        desenhar_texto(tela, "Nenhuma partida concluída ainda.", fontes["media"], COR_TEXTO_CLARO, CENTRO, 320, "centro")
    for i, item in enumerate(ranking):
        y = 145 + i * 78
        pygame.draw.rect(tela, COR_PAINEL_CLARO, (220, y, 660, 66), border_radius=10)
        desenhar_texto(tela, "{}º".format(i + 1), fontes["grande"], COR_AMARELO, 245, y + 14)
        desenhar_texto(tela, "{} pontos".format(item["pontos"]), fontes["negrito"], COR_TEXTO, 330, y + 10)
        desenhar_texto(tela, "Nível {} · Reputação {}".format(item["dificuldade"], item["reputacao"]),
                       fontes["pequena"], COR_TEXTO_CLARO, 330, y + 38)
        cor = COR_VERDE if item["resultado"] == "vitoria" else COR_VERMELHO
        etiqueta(tela, fontes, "VITÓRIA" if item["resultado"] == "vitoria" else "DERROTA", 740, y + 20, cor)
    desenhar_botao(tela, fontes, BOTAO_VOLTAR, mouse)
