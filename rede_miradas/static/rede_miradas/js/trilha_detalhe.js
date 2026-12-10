/* =========================================================
   DETALHE DA TRILHA
   Arquivo: static/rede_miradas/js/trilha_detalhe.js
   Carregado no fim do template com "defer", então o HTML
   já existe quando este código roda.

   Os dados que antes vinham de tags do Django dentro do
   <script> agora ficam em atributos da div .trilha-detalhe-page:
   - data-slug            → slug da trilha
   - data-url-progresso   → só existe quando o usuário está logado
   ========================================================= */

(function () {
    const pagina = document.querySelector('.trilha-detalhe-page');
    if (!pagina) return;

    const slug = pagina.dataset.slug || '';
    const urlProgresso = pagina.dataset.urlProgresso || '';

    const unitCards = document.querySelectorAll('.trilha-unit-card');
    const navLinks = document.querySelectorAll('.trilha-sidebar-unit-item');

    // Cria o aviso que aparece no canto da tela
    const aviso = document.createElement('div');
    aviso.setAttribute('role', 'status');
    aviso.style.cssText = 'position:fixed; right:20px; bottom:20px; z-index:1000; padding:10px 18px; border-radius:999px; background:#252b70; color:#fff; display:none;';
    document.body.appendChild(aviso);
    let timerAviso;

    function mostrarAviso(mensagem) {
        aviso.textContent = mensagem;
        aviso.style.display = 'block';
        clearTimeout(timerAviso);
        timerAviso = setTimeout(function () {
            aviso.style.display = 'none';
        }, 2000);
    }

    // AJAX: salva o progresso sem recarregar (só para quem está logado)
    function reportarProgresso(unidadeNumero) {
        if (!urlProgresso || !slug || !unidadeNumero) return;

        fetch(urlProgresso + '?slug=' + encodeURIComponent(slug) + '&unidade=' + encodeURIComponent(unidadeNumero))
            .then(function (resposta) {
                if (!resposta.ok) throw new Error('Erro ao salvar');
                mostrarAviso('Progresso salvo ✓');
            })
            .catch(function () {
                mostrarAviso('Não foi possível salvar o progresso');
            });
    }

    const params = new URLSearchParams(window.location.search);
    const paramUnidade = params.get('unidade');

    if (paramUnidade) {
        reportarProgresso(paramUnidade);
        const alvo = document.querySelector('#unidade-' + paramUnidade);
        if (alvo) {
            setTimeout(function () {
                alvo.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }, 100);
        }
    } else if (window.location.hash && window.location.hash.startsWith('#unidade-')) {
        const num = window.location.hash.replace('#unidade-', '');
        reportarProgresso(num);
    }

    // Destaca na barra lateral a unidade que está na tela
    if (unitCards.length && navLinks.length) {
        let ultimoNumeroReportado = null;
        let timerScroll = null;

        window.addEventListener('scroll', function () {
            let current = '';
            unitCards.forEach(card => {
                const cardTop = card.offsetTop - 150;
                if (window.pageYOffset >= cardTop) {
                    current = card.getAttribute('id');
                }
            });

            if (current) {
                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === '#' + current) {
                        link.classList.add('active');
                    }
                });

                const num = current.replace('unidade-', '');
                if (num && num !== ultimoNumeroReportado) {
                    ultimoNumeroReportado = num;
                    clearTimeout(timerScroll);
                    timerScroll = setTimeout(function () {
                        reportarProgresso(num);
                    }, 500);
                }
            }
        });
    }

    // Clique na barra lateral: rolagem suave até a unidade
    navLinks.forEach(link => {
        link.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId && targetId.startsWith('#')) {
                const targetElement = document.querySelector(targetId);
                if (targetElement) {
                    e.preventDefault();
                    targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
                    const num = targetId.replace('#unidade-', '');
                    reportarProgresso(num);
                }
            }
        });
    });
})();