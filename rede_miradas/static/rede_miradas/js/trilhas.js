/* =========================================================
   PÁGINA INICIAL DAS TRILHAS
   Arquivo: static/rede_miradas/js/trilhas.js
   Carregado no fim do template com "defer", então o HTML
   já existe quando este código roda.

   O que este arquivo faz:
   1. Coloca os enfeites no mesmo estilo da página de notícias
      (estrelas azul-marinho e ícones flutuantes de lápis,
      livro e mão), sem mexer na estrutura do HTML.
   2. Faz a rolagem suave do botão "Conheça as trilhas"
      quando ele aponta para uma âncora da própria página.
   ========================================================= */


/* ================= ENFEITES (estrelas e ícones flutuantes) ================= */
(function () {
    const pagina = document.querySelector('.trilhas-pagina');
    if (!pagina) return;

    // Os caminhos das imagens vêm do template (data-icone-*), porque o
    // Django não processa {% static %} dentro de arquivos .js.
    // Se o atributo não existir, usa o caminho padrão do /static/.
    const dados = pagina.dataset;
    const icones = {
        lapis: dados.iconeLapis || '/static/rede_miradas/img/icone-roteiro.png?v=5',
        livro: dados.iconeLivro || '/static/rede_miradas/img/icone-edicao.svg?v=5',
        mao:   dados.iconeMao   || '/static/rede_miradas/img/icone-equipes.png?v=5'
    };

    function criarEstrela(classeExtra) {
        const estrela = document.createElement('span');
        estrela.className = 'trilhas-deco-estrela ' + classeExtra;
        estrela.setAttribute('aria-hidden', 'true');
        return estrela;
    }

    function criarIcone(src, classesExtras) {
        const caixa = document.createElement('span');
        caixa.className = 'trilhas-deco-icone ' + classesExtras;
        caixa.setAttribute('aria-hidden', 'true');

        const img = document.createElement('img');
        img.src = src;
        img.alt = '';
        img.loading = 'lazy';
        img.decoding = 'async';

        caixa.appendChild(img);
        return caixa;
    }

    // Hero: lápis e livro nos cantos opostos aos triângulos
    const hero = pagina.querySelector('.trilhas-hero');
    if (hero) {
        hero.appendChild(criarIcone(icones.lapis, 'trilhas-deco-lapis'));
        hero.appendChild(criarIcone(icones.livro, 'trilhas-deco-livro'));
    }

    // Seção dos cards: duas estrelas no fundo e a mão nas telas largas
    const secaoCards = pagina.querySelector('.trilhas-cards-section');
    if (secaoCards) {
        secaoCards.appendChild(criarEstrela('trilhas-deco-estrela-esq'));
        secaoCards.appendChild(criarEstrela('trilhas-deco-estrela-dir'));
        secaoCards.appendChild(criarIcone(icones.mao, 'trilhas-deco-lateral trilhas-deco-mao'));
    }
})();


/* ================= ROLAGEM SUAVE DO "CONHEÇA AS TRILHAS" ================= */
(function () {
    const reduzirMovimento = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    document.querySelectorAll('.btn-conheca-trilhas[href^="#"]').forEach(function (botao) {
        botao.addEventListener('click', function (e) {
            const destino = document.querySelector(botao.getAttribute('href'));
            if (!destino) return;

            e.preventDefault();
            destino.scrollIntoView({
                behavior: reduzirMovimento ? 'auto' : 'smooth',
                block: 'start'
            });
        });
    });
})();