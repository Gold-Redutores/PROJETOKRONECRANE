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

    // Cria estrutura do Lightbox automaticamente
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

    // Navegação por teclado (ESC e Setas)
    document.addEventListener("keydown", (e) => {
        if (!lightbox.classList.contains("active")) return;
        if (e.key === "Escape") lightbox.classList.remove("active");
        if (e.key === "ArrowLeft") showPhoto(currentIndex - 1);
        if (e.key === "ArrowRight") showPhoto(currentIndex + 1);
    });
});