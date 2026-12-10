/* =========================================================
   DETALHE DA NOTÍCIA
   Arquivo: static/rede_miradas/js/noticia_detalhe.js
   Carregado no fim do template com "defer", então o HTML
   já existe quando este código roda.
   ========================================================= */


/* ================= MENU LATERAL (índice automático) ================= */
(function () {
    const texto = document.getElementById("noticia-texto");
    const indice = document.getElementById("noticia-indice");

    if (!texto || !indice) return;

    const titulos = texto.querySelectorAll("h2");

    if (titulos.length === 0) {
        indice.style.display = "none";
        return;
    }

    // Gera um id único (slug) para cada título e monta os links do menu
    titulos.forEach(function (titulo, index) {
        if (!titulo.id) {
            const slug = titulo.textContent
                .toLowerCase()
                .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
                .replace(/[^a-z0-9]+/g, "-")
                .replace(/(^-|-$)/g, "");
            titulo.id = slug || "secao-" + index;
        }

        const link = document.createElement("a");
        link.href = "#" + titulo.id;
        link.textContent = titulo.textContent;
        link.dataset.target = titulo.id;

        indice.appendChild(link);

        // Passar o mouse em cima do título no texto destaca o item no menu
        titulo.addEventListener("mouseenter", function () {
            link.classList.add("em-evidencia");
        });

        titulo.addEventListener("mouseleave", function () {
            link.classList.remove("em-evidencia");
        });
    });

    // Observa qual seção está visível e destaca o link correspondente
    const links = indice.querySelectorAll("a");

    const observer = new IntersectionObserver(
        function (entries) {
            entries.forEach(function (entry) {
                const link = indice.querySelector(
                    '[data-target="' + entry.target.id + '"]'
                );
                if (!link) return;

                if (entry.isIntersecting) {
                    links.forEach(function (l) { l.classList.remove("ativo"); });
                    link.classList.add("ativo");
                }
            });
        },
        {
            rootMargin: "-20% 0px -70% 0px"
        }
    );

    titulos.forEach(function (titulo) {
        observer.observe(titulo);
    });
})();


/* ================= ANIMAÇÃO DO BOTÃO (igual ao Comece por aqui) ================= */
(function () {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    document.querySelectorAll('.botao-leia').forEach(function (link) {
        link.addEventListener('click', function (e) {
            if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || link.target === '_blank') return;

            e.preventDefault();
            link.classList.add('animando');

            setTimeout(function () {
                window.location.href = link.href;
            }, 450);
        });
    });
})();