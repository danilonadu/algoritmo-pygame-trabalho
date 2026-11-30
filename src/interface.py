"""Componentes visuais reutilizáveis: painéis, botões, ícones, barras e gráficos."""
import math
import pygame

LARGURA = 1100
ALTURA = 700

COR_FUNDO_TOPO = (11, 17, 32)
COR_FUNDO_BASE = (22, 32, 56)
COR_PAINEL = (27, 38, 62)
COR_PAINEL_CLARO = (36, 50, 80)
COR_BORDA = (56, 74, 112)
COR_PAPEL = (244, 240, 228)
COR_TEXTO = (232, 237, 247)
COR_TEXTO_CLARO = (150, 163, 190)
COR_TEXTO_ESCURO = (38, 40, 52)
COR_DESTAQUE = (0, 200, 170)
COR_AZUL = (74, 140, 230)
COR_VERDE = (62, 196, 110)
COR_AMARELO = (244, 190, 56)
COR_LARANJA = (240, 140, 60)
COR_VERMELHO = (226, 82, 82)
COR_BOTAO = (44, 76, 124)
COR_BOTAO_HOVER = (70, 112, 170)
COR_BOTAO_OFF = (50, 56, 72)

_cache_fundo = {}


def criar_fontes():
    """Cria o dicionário de fontes usadas em todas as telas."""
    def f(tamanho, negrito=False):
        return pygame.font.SysFont("arial,helvetica,dejavusans", tamanho, bold=negrito)
    return {
        "titulo": f(68, True), "grande": f(36, True), "media": f(26),
        "negrito": f(22, True), "normal": f(20), "pequena": f(16),
        "mini": f(14), "botao": f(20, True), "numero": f(50, True),
    }


# ---------------------------------------------------------------- fundo e painéis
def desenhar_fundo(tela):
    """Desenha o fundo em degradê vertical (guardado em cache)."""
    tamanho = tela.get_size()
    if tamanho not in _cache_fundo:
        fundo = pygame.Surface(tamanho)
        for y in range(tamanho[1]):
            t = y / tamanho[1]
            cor = tuple(int(COR_FUNDO_TOPO[i] + (COR_FUNDO_BASE[i] - COR_FUNDO_TOPO[i]) * t)
                        for i in range(3))
            pygame.draw.line(fundo, cor, (0, y), (tamanho[0], y))
        _cache_fundo[tamanho] = fundo
    tela.blit(_cache_fundo[tamanho], (0, 0))


def painel(tela, rect, cor=COR_PAINEL, borda=COR_BORDA, raio=14, sombra=True):
    """Desenha um painel arredondado com sombra e borda."""
    rect = pygame.Rect(rect)
    if sombra:
        pygame.draw.rect(tela, (6, 10, 20), rect.move(3, 4), border_radius=raio)
    pygame.draw.rect(tela, cor, rect, border_radius=raio)
    if borda is not None:
        pygame.draw.rect(tela, borda, rect, 2, border_radius=raio)


def cabecalho_painel(tela, fontes, rect, titulo, icone, cor=COR_DESTAQUE):
    """Título com ícone no topo de um painel."""
    desenhar_icone(tela, icone, rect[0] + 26, rect[1] + 24, 22, cor)
    desenhar_texto(tela, titulo, fontes["negrito"], cor, rect[0] + 48, rect[1] + 11)


# ---------------------------------------------------------------- texto
def desenhar_texto(tela, texto, fonte, cor, x, y, alinhar="esq"):
    """Escreve texto alinhado à esquerda, ao centro ou à direita de x."""
    imagem = fonte.render(texto, True, cor)
    retangulo = imagem.get_rect()
    if alinhar == "centro":
        retangulo.midtop = (x, y)
    elif alinhar == "dir":
        retangulo.topright = (x, y)
    else:
        retangulo.topleft = (x, y)
    tela.blit(imagem, retangulo)
    return retangulo


def quebrar_texto(texto, fonte, largura_max):
    """Divide um texto em linhas que cabem na largura dada."""
    linhas = []
    linha = ""
    for palavra in texto.split(" "):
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


def desenhar_paragrafo(tela, texto, fonte, cor, x, y, largura, espaco=3):
    """Escreve um parágrafo com quebra automática; devolve o y final."""
    for linha in quebrar_texto(texto, fonte, largura):
        desenhar_texto(tela, linha, fonte, cor, x, y)
        y += fonte.get_linesize() + espaco
    return y


# ---------------------------------------------------------------- botões
def criar_botao(texto, x, y, largura, altura, cor=COR_BOTAO, icone=None):
    """Cria um botão (dicionário com texto, retângulo, cor e ícone)."""
    return {"texto": texto, "rect": pygame.Rect(x, y, largura, altura),
            "cor": cor, "icone": icone}


def clicou(botao, pos):
    """Retorna True se a posição do mouse está dentro do botão."""
    return botao["rect"].collidepoint(pos)


def desenhar_botao(tela, fontes, botao, mouse, ativo=True):
    """Desenha um botão com efeito de hover e estado desativado."""
    rect = botao["rect"]
    sobre = ativo and rect.collidepoint(mouse)
    if not ativo:
        cor, cor_texto, borda = COR_BOTAO_OFF, COR_TEXTO_CLARO, COR_BOTAO_OFF
    elif sobre:
        cor, cor_texto, borda = COR_BOTAO_HOVER, (255, 255, 255), COR_DESTAQUE
    else:
        cor, cor_texto, borda = botao["cor"], COR_TEXTO, COR_BORDA
    pygame.draw.rect(tela, (6, 10, 20), rect.move(0, 3), border_radius=12)
    pygame.draw.rect(tela, cor, rect, border_radius=12)
    pygame.draw.rect(tela, borda, rect, 2, border_radius=12)
    imagem = fontes["botao"].render(botao["texto"], True, cor_texto)
    if botao["icone"]:
        total = imagem.get_width() + 30
        x0 = rect.centerx - total // 2
        desenhar_icone(tela, botao["icone"], x0 + 11, rect.centery, 20, cor_texto)
        tela.blit(imagem, (x0 + 30, rect.centery - imagem.get_height() // 2))
    else:
        tela.blit(imagem, imagem.get_rect(center=rect.center))


def etiqueta(tela, fontes, texto, x, y, cor, fonte="pequena"):
    """Pequeno selo colorido (badge). Devolve a largura usada."""
    imagem = fontes[fonte].render(texto, True, (15, 20, 30))
    rect = pygame.Rect(x, y, imagem.get_width() + 18, imagem.get_height() + 6)
    pygame.draw.rect(tela, cor, rect, border_radius=10)
    tela.blit(imagem, (x + 9, y + 3))
    return rect.width


# ---------------------------------------------------------------- ícones
def desenhar_icone(tela, nome, cx, cy, tam, cor):
    """Desenha um ícone simples (formas do Pygame) centrado em (cx, cy)."""
    r = tam // 2
    esp = max(2, tam // 9)
    if nome == "lupa":
        pygame.draw.circle(tela, cor, (cx - r // 4, cy - r // 4), int(r * 0.7), esp)
        pygame.draw.line(tela, cor, (cx + r // 4, cy + r // 4), (cx + r, cy + r), esp + 1)
    elif nome == "robo":
        pygame.draw.rect(tela, cor, (cx - r, cy - r // 2, tam, int(tam * 0.7)), esp, border_radius=4)
        pygame.draw.circle(tela, cor, (cx - r // 3, cy), esp)
        pygame.draw.circle(tela, cor, (cx + r // 3, cy), esp)
        pygame.draw.line(tela, cor, (cx, cy - r // 2), (cx, cy - r), esp)
        pygame.draw.circle(tela, cor, (cx, cy - r), esp)
    elif nome == "check":
        pygame.draw.lines(tela, cor, False, [(cx - r, cy), (cx - r // 4, cy + r * 3 // 4),
                                             (cx + r, cy - r // 2)], esp + 1)
    elif nome == "x":
        pygame.draw.line(tela, cor, (cx - r * 3 // 4, cy - r * 3 // 4), (cx + r * 3 // 4, cy + r * 3 // 4), esp + 1)
        pygame.draw.line(tela, cor, (cx - r * 3 // 4, cy + r * 3 // 4), (cx + r * 3 // 4, cy - r * 3 // 4), esp + 1)
    elif nome == "alerta":
        pygame.draw.polygon(tela, cor, [(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)], esp)
        pygame.draw.line(tela, cor, (cx, cy - r // 4), (cx, cy + r // 4), esp)
        pygame.draw.circle(tela, cor, (cx, cy + r // 2), max(1, esp // 2))
    elif nome == "estrela":
        pontos = []
        for i in range(10):
            raio = r if i % 2 == 0 else r * 0.45
            ang = -math.pi / 2 + i * math.pi / 5
            pontos.append((cx + raio * math.cos(ang), cy + raio * math.sin(ang)))
        pygame.draw.polygon(tela, cor, pontos)
    elif nome == "livro":
        pygame.draw.rect(tela, cor, (cx - r, cy - r * 3 // 4, r - 1, int(tam * 0.75)), esp, border_radius=2)
        pygame.draw.rect(tela, cor, (cx + 1, cy - r * 3 // 4, r - 1, int(tam * 0.75)), esp, border_radius=2)
    elif nome == "pessoa":
        pygame.draw.circle(tela, cor, (cx, cy - r // 3), r // 2, esp)
        pygame.draw.arc(tela, cor, (cx - r, cy + r // 8, tam, tam), 0.2, math.pi - 0.2, esp)
    elif nome == "prancheta":
        pygame.draw.rect(tela, cor, (cx - r * 3 // 4, cy - r, int(tam * 0.75), tam), esp, border_radius=3)
        for dy in (-r // 3, r // 6, r * 2 // 3):
            pygame.draw.line(tela, cor, (cx - r // 2, cy + dy), (cx + r // 2, cy + dy), max(1, esp - 1))
    elif nome == "play":
        pygame.draw.polygon(tela, cor, [(cx - r // 2, cy - r), (cx - r // 2, cy + r), (cx + r, cy)])
    elif nome == "troféu":
        pygame.draw.rect(tela, cor, (cx - r // 2, cy - r, r, r), esp)
        pygame.draw.line(tela, cor, (cx, cy), (cx, cy + r // 2), esp)
        pygame.draw.line(tela, cor, (cx - r // 2, cy + r), (cx + r // 2, cy + r), esp + 1)
    elif nome == "escudo":
        pygame.draw.polygon(tela, cor, [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy),
                                        (cx, cy + r), (cx - r, cy)], esp)
    elif nome == "seta":
        pygame.draw.polygon(tela, cor, [(cx + r // 2, cy - r), (cx + r // 2, cy + r), (cx - r, cy)])
    elif nome == "seta_dir":
        pygame.draw.polygon(tela, cor, [(cx - r // 2, cy - r), (cx - r // 2, cy + r), (cx + r, cy)])
    elif nome == "relogio":
        pygame.draw.circle(tela, cor, (cx, cy), r, esp)
        pygame.draw.line(tela, cor, (cx, cy), (cx, cy - r * 2 // 3), esp)
        pygame.draw.line(tela, cor, (cx, cy), (cx + r // 2, cy), esp)


def avatar(tela, fontes, cx, cy, raio, nome, cor=COR_AZUL):
    """Círculo com a inicial do aluno."""
    pygame.draw.circle(tela, cor, (cx, cy), raio)
    pygame.draw.circle(tela, COR_TEXTO, (cx, cy), raio, 3)
    inicial = fontes["grande"].render(nome[0].upper(), True, (255, 255, 255))
    tela.blit(inicial, inicial.get_rect(center=(cx, cy)))


# ---------------------------------------------------------------- barras e gráficos
def barra(tela, rect, valor, maximo, cor, fundo=COR_BOTAO_OFF):
    """Barra de progresso horizontal."""
    rect = pygame.Rect(rect)
    pygame.draw.rect(tela, fundo, rect, border_radius=rect.height // 2)
    largura = int(rect.width * max(0, min(valor, maximo)) / maximo)
    if largura > 0:
        pygame.draw.rect(tela, cor, (rect.x, rect.y, largura, rect.height),
                         border_radius=rect.height // 2)


def barra_suspeita(tela, rect, valor):
    """Barra com 3 faixas (baixa/moderada/alta) e marcador na posição do valor."""
    rect = pygame.Rect(rect)
    faixas = [(0, 35, COR_VERDE), (35, 65, COR_AMARELO), (65, 100, COR_VERMELHO)]
    for inicio, fim, cor in faixas:
        x0 = rect.x + rect.width * inicio // 100
        x1 = rect.x + rect.width * fim // 100
        pygame.draw.rect(tela, cor, (x0, rect.y, x1 - x0 - 2, rect.height), border_radius=4)
    mx = rect.x + rect.width * valor // 100
    pygame.draw.polygon(tela, COR_TEXTO, [(mx, rect.y - 2), (mx - 7, rect.y - 11), (mx + 7, rect.y - 11)])
    pygame.draw.line(tela, COR_TEXTO, (mx, rect.y - 2), (mx, rect.bottom + 2), 3)


def pips(tela, x, y, total, restantes, cor):
    """Bolinhas de contador (cheias = restantes, vazias = gastas)."""
    for i in range(total):
        centro = (x + i * 24, y)
        if i < restantes:
            pygame.draw.circle(tela, cor, centro, 8)
        else:
            pygame.draw.circle(tela, COR_BOTAO_OFF, centro, 8)
            pygame.draw.circle(tela, COR_BORDA, centro, 8, 2)


def grafico_notas(tela, fontes, rect, provas, atividades, atual):
    """Gráfico de barras: provas (azul), atividades (verde-água) e nota atual (laranja)."""
    rect = pygame.Rect(rect)
    barras = []
    for i, nota in enumerate(provas):
        barras.append(("P{}".format(i + 1), nota, COR_AZUL))
    for i, nota in enumerate(atividades):
        barras.append(("A{}".format(i + 1), nota, COR_DESTAQUE))
    barras.append(("Hoje", atual, COR_LARANJA))

    base = rect.bottom - 20
    topo = rect.y + 16
    altura_util = base - topo
    pygame.draw.line(tela, COR_BORDA, (rect.x, base), (rect.right, base), 2)
    for ref in (50, 100):
        y = base - altura_util * ref // 100
        pygame.draw.line(tela, COR_PAINEL_CLARO, (rect.x, y), (rect.right, y), 1)
        desenhar_texto(tela, str(ref), fontes["mini"], COR_TEXTO_CLARO, rect.x, y - 15)

    espaco = rect.width // len(barras)
    largura = espaco - 8
    for i, (rotulo, nota, cor) in enumerate(barras):
        x = rect.x + i * espaco + 4
        altura = int(altura_util * nota / 100)
        pygame.draw.rect(tela, cor, (x, base - altura, largura, altura), border_radius=4)
        desenhar_texto(tela, str(nota), fontes["mini"], COR_TEXTO, x + largura // 2,
                       base - altura - 16, "centro")
        desenhar_texto(tela, rotulo, fontes["mini"], COR_TEXTO_CLARO, x + largura // 2,
                       base + 3, "centro")
