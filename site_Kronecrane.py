import os
import time
from html import escape
from pathlib import Path
from urllib.parse import quote


BASE_DIR = Path(__file__).resolve().parent
CACHE_VERSION = str(int(time.time()))

# =====================================================================
# CONFIGURAÇÃO DO PROJETO (EDITE AQUI PARA ADICIONAR UNIDADES OU BOTÕES)
# =====================================================================

TITULO_SITE = "MANUTENÇÕES KONECRANES"
LOGO_ESQUERDA = "assets/img/logo_gold.png"
LOGO_DIREITA = "assets/img/logo_konecranes.png"
FUNDO_HOME = "assets/img/fundo_hidreletrica.jpg"

UNIDADES = [
    {
        "id": "tijoa",
        "nome": "PONTE ROLANTE - TIJOA",
        "descricao": "Manutenção Preventiva e Revisão de Redutores",
        "pasta_midia": "midia/PONTE ROLANTE - TIJOA",
        "fundo": "assets/img/fundo_hidreletrica.jpg"
    },
    {
        "id": "furnas",
        "nome": "PONTE ROLANTE  - FURNAS",
        "descricao": "Inspeção Estrutural e Revisão de Redutores",
        "pasta_midia": "midia/PONTE ROLANTE - FURNAS",
        "fundo": "assets/img/fundo_hidreletrica.jpg"
    },
    {
        "id": "mascarenha_de_moraes",
        "nome": "PONTE ROLANTE - MASCARENHA DE MORAES",
        "descricao": "Manutenção Preventiva e Revisão de Redutores",
        "pasta_midia": "midia/PONTE ROLANTE - MASCARENHA DE MORAES",
        "fundo": "assets/img/fundo_hidreletrica.jpg"
    },
    {
        "id": "manso",
        "nome": "PONTE ROLANTE - MANSO",
        "descricao": "Manutenção Preventiva e Revisão de Redutores",
        "pasta_midia": "midia/PONTE ROLANTE - MANSO",
        "fundo": "assets/img/fundo_hidreletrica.jpg"
    },
]

CATEGORIAS_FOTOS = [
    {"id": "desmontagem", "titulo": "Fotos Desmontagem", "icone": "🔧"},
    {"id": "dimensional", "titulo": "Dimensional", "icone": "📐"},
    {"id": "montagem", "titulo": "Fotos de Montagem", "icone": "⚙️"},
]

CATEGORIAS_LAUDOS = [
    {"id": "laudos-dimensionais", "pasta": "Laudos - Dimensionais", "titulo": "Laudos - Dimensionais", "icone": "📐"},
    {"id": "laudos-end", "pasta": "Laudos - END", "titulo": "Laudos - END", "icone": "🧪"},
    {"id": "laudos-analises-vibracao", "pasta": "Laudos - Análises de Vibração", "titulo": "Laudos - Análises de Vibração", "icone": "〽️"},
]

SUBPASTAS_END = [
    {"id": "liquidos-penetrantes", "pasta": "Liquidos Penetrantes", "titulo": "Liquidos Penetrantes", "icone": "💧"},
    {"id": "particulas-magneticas", "pasta": "Particulas Magnéticas", "titulo": "Particulas Magnéticas", "icone": "🧲"},
    {"id": "eddy-current", "pasta": "Eddy Current", "titulo": "Eddy Current", "icone": "⚡"},
]

PARTES_DIMENSIONAL = [
    {"id": "red_direcao_carro", "titulo": "RED DIRECAO CARRO"},
    {"id": "red_principal", "titulo": "RED PRINCIPAL"},
    {"id": "red_translacao_ponte", "titulo": "RED TRANSLACAO PONTE"},
]

DOCUMENTOS_OCULTOS = {"rd540.pdf", "rd435.pdf", "konecranes.pdf"}

# =====================================================================
# FUNÇÃO AUXILIAR PARA CODIFICAR CAMINHOS UMA ÚNICA VEZ
# =====================================================================

def url_path(caminho: str) -> str:
    """
    Codifica um caminho relativo para uso em href/src, garantindo que
    a codificação ocorra UMA ÚNICA VEZ (evita %2520).
    """
    return quote(caminho.replace(os.sep, "/"), safe="/")

# =====================================================================
# CSS E JS
# =====================================================================

CSS_CONTENT = """
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
}

body {
    min-height: 100vh;
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #ffffff;
    display: flex;
    flex-direction: column;
}

.overlay {
    min-height: 100vh;
    background: rgba(10, 20, 35, 0.72);
    backdrop-filter: blur(3px);
    display: flex;
    flex-direction: column;
}

header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 40px;
    background: rgba(0, 0, 0, 0.65);
    border-bottom: 2px solid #f59e0b;
    box-shadow: 0 4px 15px rgba(0,0,0,0.4);
}

header img.logo {
    height: 60px;
    max-width: 180px;
    object-fit: contain;
    background: rgba(255, 255, 255, 0.9);
    padding: 6px 12px;
    border-radius: 6px;
}

header h1 {
    font-size: 1.8rem;
    letter-spacing: 2px;
    text-align: center;
    color: #ffffff;
    text-transform: uppercase;
    font-weight: 700;
}

main {
    flex: 1;
    max-width: 1200px;
    width: 100%;
    margin: 0 auto;
    padding: 40px 20px;
}

.page-title {
    text-align: center;
    margin-bottom: 35px;
}

.page-title h2 {
    font-size: 2rem;
    margin-bottom: 8px;
    color: #f59e0b;
}

.page-title p {
    font-size: 1.1rem;
    color: #d1d5db;
}

.grid-botoes {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 25px;
    margin-top: 20px;
}

.card-btn {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 12px;
    padding: 30px 25px;
    text-decoration: none;
    color: #ffffff;
    transition: all 0.3s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    backdrop-filter: blur(8px);
}

.card-btn:hover {
    transform: translateY(-6px);
    background: rgba(245, 158, 11, 0.25);
    border-color: #f59e0b;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
}

.card-btn .icon {
    font-size: 2.5rem;
    margin-bottom: 15px;
}

.card-btn h3 {
    font-size: 1.3rem;
    margin-bottom: 8px;
}

.card-btn span {
    font-size: 0.9rem;
    color: #d1d5db;
}

.btn-voltar {
    display: inline-block;
    margin-bottom: 25px;
    padding: 10px 20px;
    background: rgba(255, 255, 255, 0.15);
    color: #fff;
    text-decoration: none;
    border-radius: 6px;
    font-weight: 600;
    transition: 0.2s;
}

.btn-voltar:hover {
    background: #f59e0b;
    color: #000;
}

.google-photos-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    grid-auto-rows: 200px;
    gap: 8px;
    background: #ffffff;
    padding: 12px;
    border-radius: 12px;
}

.photo-item {
    position: relative;
    overflow: hidden;
    border-radius: 4px;
    cursor: pointer;
    background: #e5e7eb;
}

.photo-item img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.3s ease;
}

.photo-item:hover img {
    transform: scale(1.05);
}

.lightbox {
    display: none;
    position: fixed;
    z-index: 9999;
    inset: 0;
    background: rgba(0, 0, 0, 0.95);
    justify-content: center;
    align-items: center;
    flex-direction: column;
}

.lightbox.active {
    display: flex;
}

.lightbox img {
    max-width: 90%;
    max-height: 82vh;
    border-radius: 4px;
    box-shadow: 0 0 30px rgba(0,0,0,0.8);
}

.lightbox-caption {
    color: #e5e7eb;
    margin-top: 12px;
    font-size: 0.95rem;
}

.lightbox-close, .lightbox-prev, .lightbox-next {
    position: absolute;
    color: white;
    font-size: 2.2rem;
    cursor: pointer;
    background: rgba(255,255,255,0.1);
    border: none;
    border-radius: 50%;
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: 0.2s;
}

.lightbox-close:hover, .lightbox-prev:hover, .lightbox-next:hover {
    background: rgba(255,255,255,0.3);
}

.lightbox-close { top: 20px; right: 30px; }
.lightbox-prev { left: 25px; top: 50%; transform: translateY(-50%); }
.lightbox-next { right: 25px; top: 50%; transform: translateY(-50%); }

.laudos-list {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.laudo-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(255, 255, 255, 0.12);
    padding: 18px 25px;
    border-radius: 8px;
    border-left: 4px solid #f59e0b;
}

.laudo-item a {
    background: #f59e0b;
    color: #000;
    padding: 8px 18px;
    border-radius: 6px;
    text-decoration: none;
    font-weight: bold;
}

.documentos-section {
    margin-bottom: 25px;
}

.documentos-section h3 {
    margin-bottom: 12px;
    color: #f59e0b;
}

.documentos-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.documento-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    background: rgba(255, 255, 255, 0.12);
    padding: 14px 18px;
    border-radius: 8px;
    border-left: 4px solid #f59e0b;
}

.documento-item a {
    flex-shrink: 0;
    background: #f59e0b;
    color: #000;
    padding: 8px 18px;
    border-radius: 6px;
    text-decoration: none;
    font-weight: bold;
}

@media (max-width: 768px) {
    header {
        flex-direction: column;
        gap: 12px;
        padding: 15px;
    }
    header h1 {
        font-size: 1.3rem;
    }
    .documento-item,
    .laudo-item {
        align-items: flex-start;
        flex-direction: column;
    }
}
"""

JS_CONTENT = """
document.addEventListener("DOMContentLoaded", () => {
    const documentosOcultos = new Set(["rd540.pdf", "rd435.pdf", "konecranes.pdf"]);
    document.querySelectorAll(".documento-item, .laudo-item").forEach((item) => {
        const nome = item.querySelector("strong");
        if (nome && documentosOcultos.has(nome.textContent.trim().toLowerCase())) {
            item.remove();
        }
    });

    const photos = Array.from(document.querySelectorAll(".photo-item img"));
    if (photos.length === 0) return;

    const lightbox = document.createElement("div");
    lightbox.className = "lightbox";
    lightbox.innerHTML = `
        <button class="lightbox-close" title="Fechar">&times;</button>
        <button class="lightbox-prev" title="Anterior">&#10094;</button>
        <img src="" alt="Visualização">
        <div class="lightbox-caption"></div>
        <button class="lightbox-next" title="Próxima">&#10095;</button>
    `;
    document.body.appendChild(lightbox);

    const lbImg = lightbox.querySelector("img");
    const lbCaption = lightbox.querySelector(".lightbox-caption");
    let currentIndex = 0;

    function showPhoto(index) {
        if (index < 0) index = photos.length - 1;
        if (index >= photos.length) index = 0;
        currentIndex = index;
        lbImg.src = photos[currentIndex].src;
        lbCaption.textContent = `${photos[currentIndex].alt} (${currentIndex + 1} de ${photos.length})`;
        lightbox.classList.add("active");
    }

    photos.forEach((img, idx) => {
        img.parentElement.addEventListener("click", () => showPhoto(idx));
    });

    lightbox.querySelector(".lightbox-close").addEventListener("click", () => lightbox.classList.remove("active"));
    lightbox.querySelector(".lightbox-prev").addEventListener("click", () => showPhoto(currentIndex - 1));
    lightbox.querySelector(".lightbox-next").addEventListener("click", () => showPhoto(currentIndex + 1));

    document.addEventListener("keydown", (e) => {
        if (!lightbox.classList.contains("active")) return;
        if (e.key === "Escape") lightbox.classList.remove("active");
        if (e.key === "ArrowLeft") showPhoto(currentIndex - 1);
        if (e.key === "ArrowRight") showPhoto(currentIndex + 1);
    });
});
"""

# =====================================================================
# FUNÇÕES GERADORAS DE HTML
# =====================================================================

def gerar_cabecalho(nivel_pasta=""):
    return f"""
    <header>
        <img src="{nivel_pasta}{LOGO_ESQUERDA}" alt="Logo Konecranes" class="logo">
        <h1>{TITULO_SITE}</h1>
        <img src="{nivel_pasta}{LOGO_DIREITA}" alt="Logo Gold Máquinas" class="logo">
    </header>
    """

def template_base(titulo_aba, fundo_url, conteudo_main, nivel_pasta=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
    <meta http-equiv="Pragma" content="no-cache">
    <meta http-equiv="Expires" content="0">
    <title>{titulo_aba} - {TITULO_SITE}</title>
    <link rel="stylesheet" href="{nivel_pasta}assets/css/style.css?v={CACHE_VERSION}">
</head>
<body style="background-image: url('{fundo_url}');">
    <div class="overlay">
        {gerar_cabecalho(nivel_pasta)}
        <main>
            {conteudo_main}
        </main>
    </div>
    <script src="{nivel_pasta}assets/js/gallery.js?v={CACHE_VERSION}"></script>
</body>
</html>
"""

def listar_arquivos(pasta, extensoes):
    if not os.path.exists(pasta):
        os.makedirs(pasta, exist_ok=True)
        return []
    return sorted([
        f for f in os.listdir(pasta)
        if f.lower().endswith(extensoes)
        and not (".pdf" in extensoes and f.casefold() in DOCUMENTOS_OCULTOS)
    ])

def listar_laudos(pasta_unidade, extensoes):
    pasta_unidade = Path(pasta_unidade)
    if not pasta_unidade.exists():
        return []

    encontrados = {}
    for arquivo in pasta_unidade.rglob("*"):
        if not arquivo.is_file() or not arquivo.name.lower().endswith(extensoes):
            continue
        if arquivo.suffix.lower() == ".pdf" and arquivo.name.casefold() in DOCUMENTOS_OCULTOS:
            continue

        chave = arquivo.name.casefold()
        if chave not in encontrados:
            encontrados[chave] = arquivo

    return sorted(encontrados.values(), key=lambda arquivo: arquivo.name.casefold())

def localizar_pasta(pasta_raiz, nome):
    pasta_raiz = Path(pasta_raiz)
    pasta_exata = pasta_raiz / nome
    if pasta_exata.exists():
        return pasta_exata

    nome_normalizado = " ".join(nome.split()).casefold()
    if pasta_raiz.exists():
        for pasta in pasta_raiz.iterdir():
            if pasta.is_dir() and " ".join(pasta.name.split()).casefold() == nome_normalizado:
                return pasta

    pasta_raiz.mkdir(parents=True, exist_ok=True)
    return pasta_exata

def construir_site():
    pasta_assets = BASE_DIR / "assets"
    pasta_unidades = BASE_DIR / "unidades"
    os.makedirs(pasta_assets / "css", exist_ok=True)
    os.makedirs(pasta_assets / "js", exist_ok=True)
    os.makedirs(pasta_assets / "img", exist_ok=True)
    os.makedirs(pasta_unidades, exist_ok=True)

    # Garante que o GitHub Pages não processe com Jekyll
    (BASE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    with open(pasta_assets / "css" / "style.css", "w", encoding="utf-8") as f:
        f.write(CSS_CONTENT.strip())

    with open(pasta_assets / "js" / "gallery.js", "w", encoding="utf-8") as f:
        f.write(JS_CONTENT.strip())

    # index.html
    botoes_unidades_html = ""
    for u in UNIDADES:
        botoes_unidades_html += f"""
        <a href="unidades/{u['id']}.html" class="card-btn">
            <div class="icon">🏗️</div>
            <h3>{u['nome']}</h3>
            <span>{u['descricao']}</span>
        </a>
        """

    conteudo_home = f"""
    <div class="page-title">
        <h2>Unidades em Manutenção</h2>
        <p>Selecione um equipamento abaixo para acessar registros fotográficos, dimensionais e laudos.</p>
    </div>
    <div class="grid-botoes">
        {botoes_unidades_html}
    </div>
    """

    with open(BASE_DIR / "index.html", "w", encoding="utf-8") as f:
        f.write(template_base("Início", FUNDO_HOME, conteudo_home, nivel_pasta=""))

    for u in UNIDADES:
        uid = u["id"]
        pasta_unidade_relativa = u["pasta_midia"].replace("/", os.sep).replace("\\", os.sep)
        pasta_unidade = BASE_DIR / pasta_unidade_relativa
        # Caminho web SEM codificação (a codificação ocorre apenas em url_path)
        pasta_unidade_web = pasta_unidade_relativa.replace(os.sep, "/")
        os.makedirs(pasta_unidade, exist_ok=True)

        for cat in CATEGORIAS_FOTOS:
            os.makedirs(pasta_unidade / cat["id"], exist_ok=True)
            if cat["id"] == "dimensional":
                for parte in PARTES_DIMENSIONAL:
                    os.makedirs(pasta_unidade / cat["id"] / parte["id"], exist_ok=True)

        pasta_laudos = pasta_unidade / "laudos"
        os.makedirs(pasta_laudos, exist_ok=True)
        for categoria_laudo in CATEGORIAS_LAUDOS:
            pasta_categoria = localizar_pasta(pasta_laudos, categoria_laudo["pasta"])
            os.makedirs(pasta_categoria, exist_ok=True)
            if categoria_laudo["id"] == "laudos-end":
                for subpasta_end in SUBPASTAS_END:
                    pasta_subend = localizar_pasta(pasta_categoria, subpasta_end["pasta"])
                    os.makedirs(pasta_subend, exist_ok=True)

        caminho_fundo_unidade = f"../{u['fundo']}"

        botoes_internos = ""
        for cat in CATEGORIAS_FOTOS:
            descricao_categoria = (
                "Abrir pastas do dimensional"
                if cat["id"] == "dimensional"
                else "Abrir galeria de fotos"
            )
            botoes_internos += f"""
            <a href="{uid}_{cat['id']}.html" class="card-btn">
                <div class="icon">{cat['icone']}</div>
                <h3>{cat['titulo']}</h3>
                <span>{descricao_categoria}</span>
            </a>
            """

        botoes_internos += f"""
        <a href="{uid}_laudos.html" class="card-btn">
            <div class="icon">📄</div>
            <h3>Laudos Técnicos</h3>
            <span>Visualizar e baixar documentos</span>
        </a>
        """

        conteudo_unidade = f"""
        <a href="../index.html" class="btn-voltar">← Voltar para Unidades</a>
        <div class="page-title">
            <h2>{u['nome']}</h2>
            <p>{u['descricao']}</p>
        </div>
        <div class="grid-botoes">
            {botoes_internos}
        </div>
        """

        with open(pasta_unidades / f"{uid}.html", "w", encoding="utf-8") as f:
            f.write(template_base(u["nome"], caminho_fundo_unidade, conteudo_unidade, nivel_pasta="../"))

        # Galerias
        for cat in CATEGORIAS_FOTOS:
            if cat["id"] == "dimensional":
                botoes_partes = ""
                for parte in PARTES_DIMENSIONAL:
                    botoes_partes += f"""
                    <a href="{uid}_{cat['id']}_{parte['id']}.html" class="card-btn">
                        <div class="icon">📁</div>
                        <h3>{parte['titulo']}</h3>
                        <span>Abrir fotos</span>
                    </a>
                    """

                conteudo_dimensional = f"""
                <a href="{uid}.html" class="btn-voltar">← Voltar para {u['nome']}</a>
                <div class="page-title">
                    <h2>Dimensional</h2>
                    <p>{u['nome']}</p>
                </div>
                <div class="grid-botoes">
                    {botoes_partes}
                </div>
                """

                with open(pasta_unidades / f"{uid}_{cat['id']}.html", "w", encoding="utf-8") as f:
                    f.write(template_base(f"Dimensional - {u['nome']}", caminho_fundo_unidade, conteudo_dimensional, nivel_pasta="../"))

                for parte in PARTES_DIMENSIONAL:
                    pasta_fotos = os.path.join(pasta_unidade, cat["id"], parte["id"])
                    pasta_fotos_relativa = f"{pasta_unidade_web}/{cat['id']}/{parte['id']}"
                    fotos = listar_arquivos(pasta_fotos, (".jpg", ".jpeg", ".png", ".webp"))
                    pdfs = listar_arquivos(pasta_fotos, (".pdf",))

                    bloco_documentos = ""
                    if pdfs:
                        itens_documentos = ""
                        for pdf in pdfs:
                            # CORREÇÃO: url_path codifica uma única vez
                            href = url_path(f"../{pasta_fotos_relativa}/{pdf}")
                            itens_documentos += f"""
                            <div class="documento-item">
                                <span>📄 <strong>{escape(pdf)}</strong></span>
                                <a href="{href}" target="_blank">Abrir / Baixar</a>
                            </div>
                            """
                        bloco_documentos = f"""
                        <section class="documentos-section">
                            <h3>Documentos dimensionais</h3>
                            <div class="documentos-list">{itens_documentos}</div>
                        </section>
                        """

                    if fotos:
                        itens_galeria = ""
                        for foto in fotos:
                            src = url_path(f"../{pasta_fotos_relativa}/{foto}")
                            itens_galeria += f"""
                            <div class="photo-item">
                                <img src="{src}" alt="{escape(foto)}" loading="lazy">
                            </div>
                            """
                        bloco_galeria = f'<div class="google-photos-grid">{itens_galeria}</div>'
                    else:
                        bloco_galeria = f"""
                        <div style="text-align:center; padding: 40px; background: rgba(0,0,0,0.4); border-radius: 10px;">
                            <p>Nenhuma foto adicionada ainda na pasta <code>{pasta_fotos_relativa}/</code>.</p>
                        </div>
                        """

                    conteudo_galeria = f"""
                    <a href="{uid}_{cat['id']}.html" class="btn-voltar">← Voltar para Dimensional</a>
                    <div class="page-title">
                        <h2>{parte['titulo']}</h2>
                        <p>{u['nome']}</p>
                    </div>
                    {bloco_documentos}
                    {bloco_galeria}
                    """

                    with open(pasta_unidades / f"{uid}_{cat['id']}_{parte['id']}.html", "w", encoding="utf-8") as f:
                        f.write(template_base(f"{parte['titulo']} - {u['nome']}", caminho_fundo_unidade, conteudo_galeria, nivel_pasta="../"))
                continue

            pasta_fotos = os.path.join(pasta_unidade, cat["id"])
            pasta_fotos_relativa = f"{pasta_unidade_web}/{cat['id']}"
            fotos = listar_arquivos(pasta_fotos, (".jpg", ".jpeg", ".png", ".webp"))
            pdfs = listar_arquivos(pasta_fotos, (".pdf",))

            bloco_documentos = ""
            if pdfs:
                itens_documentos = ""
                for pdf in pdfs:
                    href = url_path(f"../{pasta_fotos_relativa}/{pdf}")
                    itens_documentos += f"""
                    <div class="documento-item">
                        <span>📄 <strong>{escape(pdf)}</strong></span>
                        <a href="{href}" target="_blank">Abrir / Baixar</a>
                    </div>
                    """
                bloco_documentos = f"""
                <section class="documentos-section">
                    <h3>Documentos</h3>
                    <div class="documentos-list">{itens_documentos}</div>
                </section>
                """

            if fotos:
                itens_galeria = ""
                for foto in fotos:
                    src = url_path(f"../{pasta_fotos_relativa}/{foto}")
                    itens_galeria += f"""
                    <div class="photo-item">
                        <img src="{src}" alt="{escape(foto)}" loading="lazy">
                    </div>
                    """
                bloco_galeria = f'<div class="google-photos-grid">{itens_galeria}</div>'
            else:
                bloco_galeria = f"""
                <div style="text-align:center; padding: 40px; background: rgba(0,0,0,0.4); border-radius: 10px;">
                    <p>Nenhuma foto adicionada ainda na pasta <code>{pasta_fotos_relativa}/</code>.</p>
                </div>
                """

            conteudo_galeria = f"""
            <a href="{uid}.html" class="btn-voltar">← Voltar para {u['nome']}</a>
            <div class="page-title">
                <h2>{cat['titulo']}</h2>
                <p>{u['nome']}</p>
            </div>
            {bloco_documentos}
            {bloco_galeria}
            """

            with open(pasta_unidades / f"{uid}_{cat['id']}.html", "w", encoding="utf-8") as f:
                f.write(template_base(f"{cat['titulo']} - {u['nome']}", caminho_fundo_unidade, conteudo_galeria, nivel_pasta="../"))

        # Laudos
        botoes_laudos = ""
        for categoria_laudo in CATEGORIAS_LAUDOS:
            botoes_laudos += f"""
            <a href="{uid}_{categoria_laudo['id']}.html" class="card-btn">
                <div class="icon">{categoria_laudo['icone']}</div>
                <h3>{categoria_laudo['titulo']}</h3>
                <span>Abrir documentos</span>
            </a>
            """

        conteudo_laudos = f"""
        <a href="{uid}.html" class="btn-voltar">← Voltar para {u['nome']}</a>
        <div class="page-title">
            <h2>Laudos Técnicos</h2>
            <p>{u['nome']}</p>
        </div>
        <div class="grid-botoes">
            {botoes_laudos}
        </div>
        """

        with open(pasta_unidades / f"{uid}_laudos.html", "w", encoding="utf-8") as f:
            f.write(template_base(f"Laudos - {u['nome']}", caminho_fundo_unidade, conteudo_laudos, nivel_pasta="../"))

        for categoria_laudo in CATEGORIAS_LAUDOS:
            pasta_categoria = localizar_pasta(pasta_laudos, categoria_laudo["pasta"])
            pasta_categoria_relativa = f"{pasta_unidade_web}/laudos/{pasta_categoria.name}"

            if categoria_laudo["id"] == "laudos-end":
                botoes_end = ""
                for subpasta_end in SUBPASTAS_END:
                    botoes_end += f"""
                    <a href="{uid}_{subpasta_end['id']}.html" class="card-btn">
                        <div class="icon">{subpasta_end['icone']}</div>
                        <h3>{subpasta_end['titulo']}</h3>
                        <span>Abrir documentos</span>
                    </a>
                    """

                conteudo_end = f"""
                <a href="{uid}_laudos.html" class="btn-voltar">← Voltar para Laudos Técnicos</a>
                <div class="page-title">
                    <h2>Laudos - END</h2>
                    <p>{u['nome']}</p>
                </div>
                <div class="grid-botoes">
                    {botoes_end}
                </div>
                """

                with open(pasta_unidades / f"{uid}_laudos-end.html", "w", encoding="utf-8") as f:
                    f.write(template_base(
                        f"Laudos - END - {u['nome']}",
                        caminho_fundo_unidade,
                        conteudo_end,
                        nivel_pasta="../",
                    ))

                for subpasta_end in SUBPASTAS_END:
                    pasta_subend = localizar_pasta(pasta_categoria, subpasta_end["pasta"])
                    pasta_subend_relativa = (
                        f"{pasta_unidade_web}/laudos/"
                        f"{pasta_categoria.name}/"
                        f"{pasta_subend.name}"
                    )
                    laudos_end = listar_arquivos(
                        pasta_subend,
                        (".pdf", ".doc", ".docx", ".xlsx"),
                    )

                    if laudos_end:
                        itens_end = ""
                        for nome_doc in laudos_end:
                            doc = pasta_subend / nome_doc
                            # CORREÇÃO: url_path codifica UMA ÚNICA VEZ
                            href = url_path(f"../{pasta_subend_relativa}/{nome_doc}")
                            href = f"{href}?v={doc.stat().st_mtime_ns}"
                            itens_end += f"""
                            <div class="laudo-item">
                                <span>📄 <strong>{escape(nome_doc)}</strong></span>
                                <a href="{href}" target="_blank">Abrir / Baixar</a>
                            </div>
                            """
                        bloco_end = f'<div class="laudos-list">{itens_end}</div>'
                    else:
                        bloco_end = f"""
                        <div style="text-align:center; padding: 40px; background: rgba(0,0,0,0.4); border-radius: 10px;">
                            <p>Nenhum documento adicionado ainda na pasta <code>{pasta_subend_relativa}/</code>.</p>
                        </div>
                        """

                    conteudo_subend = f"""
                    <a href="{uid}_laudos-end.html" class="btn-voltar">← Voltar para Laudos - END</a>
                    <div class="page-title">
                        <h2>{subpasta_end['titulo']}</h2>
                        <p>{u['nome']}</p>
                    </div>
                    {bloco_end}
                    """

                    with open(pasta_unidades / f"{uid}_{subpasta_end['id']}.html", "w", encoding="utf-8") as f:
                        f.write(template_base(
                            f"{subpasta_end['titulo']} - {u['nome']}",
                            caminho_fundo_unidade,
                            conteudo_subend,
                            nivel_pasta="../",
                        ))
                continue

            laudos = [
                arquivo for arquivo in listar_arquivos(
                    pasta_categoria,
                    (".pdf", ".doc", ".docx", ".xlsx"),
                )
            ]

            if laudos:
                itens_laudos = ""
                for nome_doc in laudos:
                    doc = pasta_categoria / nome_doc
                    # CORREÇÃO: url_path codifica UMA ÚNICA VEZ
                    href = url_path(f"../{pasta_categoria_relativa}/{nome_doc}")
                    href = f"{href}?v={doc.stat().st_mtime_ns}"
                    itens_laudos += f"""
                    <div class="laudo-item">
                        <span>📄 <strong>{escape(nome_doc)}</strong></span>
                        <a href="{href}" target="_blank">Abrir / Baixar</a>
                    </div>
                    """
                bloco_laudos = f'<div class="laudos-list">{itens_laudos}</div>'
            else:
                bloco_laudos = f"""
                <div style="text-align:center; padding: 40px; background: rgba(0,0,0,0.4); border-radius: 10px;">
                    <p>Nenhum documento adicionado ainda na pasta <code>{pasta_categoria_relativa}/</code>.</p>
                </div>
                """

            conteudo_categoria = f"""
            <a href="{uid}_laudos.html" class="btn-voltar">← Voltar para Laudos Técnicos</a>
            <div class="page-title">
                <h2>{categoria_laudo['titulo']}</h2>
                <p>{u['nome']}</p>
            </div>
            {bloco_laudos}
            """

            with open(pasta_unidades / f"{uid}_{categoria_laudo['id']}.html", "w", encoding="utf-8") as f:
                f.write(template_base(
                    f"{categoria_laudo['titulo']} - {u['nome']}",
                    caminho_fundo_unidade,
                    conteudo_categoria,
                    nivel_pasta="../",
                ))

    print("Site gerado com sucesso! Abra o arquivo 'index.html' no navegador para testar.")

if __name__ == "__main__":
    construir_site()