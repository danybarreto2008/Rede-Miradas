/* ================= BUSCA COM AJAX ================= */
(function () {
    const input = document.getElementById('campo-busca');
    if (!input) return;

    const form = input.closest('form');
    let temporizador;

    function buscar() {
        const termo = input.value;
        const url = window.location.pathname + '?q=' + encodeURIComponent(termo);

        // 1. Pede a página ao Django, sem recarregar (X-Requested-With evita avisos acumulados na sessão)
        fetch(url, {
            headers: { 'X-Requested-With': 'XMLHttpRequest' }
        })
            .then(function (resposta) {
                if (!resposta.ok) throw new Error('Erro na busca');
                return resposta.text();
            })
            .then(function (html) {
                // Se a pessoa já digitou outra coisa, ignora esta resposta
                if (termo !== input.value) return;

                // 2. Transforma o texto recebido em HTML
                const novaPagina = new DOMParser().parseFromString(html, 'text/html');

                // 3. Troca só as áreas de resultado (checa se existem antes para não quebrar)
                ['area-destaque', 'grid-noticias', 'area-secundarios', 'area-outros'].forEach(function (id) {
                    const atual = document.getElementById(id);
                    const novo = novaPagina.getElementById(id);
                    if (atual && novo) {
                        atual.innerHTML = novo.innerHTML;
                    }
                });

                // 4. Atualiza o endereço (o "Carregar mais" usa o ?q=)
                history.replaceState(null, '', url);
            })
            .catch(function () {
                form.submit(); // se der erro, busca do jeito antigo
            });
    }

    // Busca 600ms depois que a pessoa para de digitar
    input.addEventListener('input', function () {
        clearTimeout(temporizador);
        temporizador = setTimeout(buscar, 600);
    });

    // Enter ou clique na lupa
    form.addEventListener('submit', function (e) {
        e.preventDefault();
        clearTimeout(temporizador);
        buscar();
    });
})();


/* ================= CARREGAR MAIS ================= */
(function () {
    const area = document.getElementById('area-outros');
    if (!area) return;

    // O clique é "escutado" na área, pois o botão é recriado a cada busca
    area.addEventListener('click', function (e) {
        const botao = e.target.closest('#botao-carregar-mais');
        if (!botao || botao.disabled) return;

        const secao = botao.closest('.outros-posts');
        const grid = secao.querySelector('#grid-outros-posts');
        const proximaPagina = Number(secao.dataset.paginaAtual) + 1;
        const busca = new URLSearchParams(window.location.search).get('q') || '';

        botao.disabled = true;
        botao.textContent = 'Carregando...';

        fetch(secao.dataset.urlCarregar + '?pagina=' + proximaPagina + '&q=' + encodeURIComponent(busca))
            .then(function (resposta) {
                if (!resposta.ok) throw new Error('Erro ao carregar');
                return resposta.text();
            })
            .then(function (html) {
                grid.insertAdjacentHTML('beforeend', html);
                secao.dataset.paginaAtual = proximaPagina;

                if (!html.trim() || proximaPagina >= Number(secao.dataset.totalPaginas)) {
                    botao.remove();
                } else {
                    botao.disabled = false;
                    botao.innerHTML = 'Carregar mais <span>→</span>';
                }
            })
            .catch(function () {
                botao.disabled = false;
                botao.innerHTML = 'Carregar mais <span>→</span>';
            });
    });
})();


/* ================= ANIMAÇÃO DO BOTÃO ================= */
(function () {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    // Escuta no documento, para funcionar também no destaque trazido pela busca
    document.addEventListener('click', function (e) {
        const link = e.target.closest('.botao-leia');
        if (!link || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || link.target === '_blank') return;

        e.preventDefault();
        link.classList.add('animando');

        setTimeout(function () {
            window.location.href = link.href;
        }, 450);
    });

    window.addEventListener('pageshow', function () {
        document.querySelectorAll('.botao-leia.animando').forEach(function (link) {
            link.classList.remove('animando');
        });
    });
})();