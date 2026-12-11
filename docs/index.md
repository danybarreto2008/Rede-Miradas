# Manual do Usuário — Rede Miradas

*Plataforma web para aprendizado e produção audiovisual — Projeto Miradas, IFRN Campus São Paulo do Potengi*

Autoria: Ana Júlia Belchior, Danielly Rodrigues e Hemerson Daniel · Versão 1.0 · Dezembro de 2026

## 1. Apresentação

A **Rede Miradas** é a plataforma digital do **Projeto Miradas — Festival de Curtas-Metragens**. Ela reúne, em um só lugar, trilhas de aprendizagem sobre produção audiovisual, notícias do festival, perfis de realizadores, um sistema de selos (conquistas) e a votação do Júri Popular.

Este manual explica, passo a passo, como usar cada parte do site. Ele é destinado a:

- **Estudantes** que querem aprender a produzir um curta-metragem;
- **Professores** que acompanham as equipes;
- **Visitantes e público** que querem conhecer os curtas e votar;
- **Administradores** que mantêm o conteúdo do site (capítulo 12).

> **Observação:** este manual descreve o sistema como ele está implementado no código atual do projeto. Algumas funcionalidades previstas no Documento de Requisitos ainda não existem na versão atual (veja o capítulo 14).

## 2. Antes de começar

### 2.1 O que você precisa

- Um computador, tablet ou celular com acesso à internet;
- Um navegador atualizado (Chrome, Edge, Firefox ou Safari);
- Para votar, criar perfil e acompanhar seu progresso: uma conta na Rede Miradas.

### 2.2 Tipos de usuário

| Tipo | Como entra | O que pode fazer |
| --- | --- | --- |
| **Visitante** | Não precisa entrar | Ver a página inicial, as trilhas, as notícias e a página "Como tudo começou" |
| **Aluno** | Conta SUAP (IFRN) | Tudo do visitante, mais painel do estudante, histórico das trilhas, perfil, selos e votação |
| **Professor** | Conta SUAP (IFRN) | Mesmos recursos, com painel próprio de professor |
| **Usuário comum** | E-mail e senha, ou conta Google | Mesmos recursos de conta: painel, histórico das trilhas, perfil, selos e votação |
| **Administrador** | Login administrativo próprio | Gerencia todo o conteúdo do site |

O sistema identifica sozinho se uma conta SUAP é de **aluno** ou de **professor**, de acordo com o vínculo cadastrado no SUAP.

## 3. Conhecendo o menu

O menu fica no topo de todas as páginas (e vira um botão **Menu** no celular). Os itens são:

| Item do menu | Para que serve |
| --- | --- |
| **Comece por aqui** | Página inicial do site |
| **Trilhas de aprendizagem** | Cursos práticos de produção audiovisual |
| **Notícias** | Novidades do festival e do projeto |
| **Como tudo começou** | História do Miradas |
| **Painel Admin** | Aparece só para administradores |
| **Meu perfil** | Aparece depois que você entra |
| **Sair** | Aparece depois que você entra |
| **Entrar / Cadastrar-se** | Aparecem para quem ainda não entrou |

No rodapé há links para **Curtas, Edições anteriores, Regulamento, Participação, Júri Popular, Resultados**, além das informações institucionais (**Sobre o projeto, IFRN, Contato**) e do **Acesso Administrativo**.

## 4. Criar conta e entrar

Você pode entrar de três formas. Escolha a que preferir na tela de login.

### 4.1 Entrar com SUAP (alunos e professores do IFRN)

1. Clique em **Entrar**.
2. Clique em **Entrar com SUAP**.
3. Informe sua matrícula e senha do SUAP na página do IFRN e autorize o acesso.
4. Você volta para a Rede Miradas já logado(a). Na primeira vez, o perfil é criado automaticamente.

### 4.2 Entrar com Google

1. Clique em **Entrar** e depois em **Entrar com Google**.
2. Escolha sua conta Google e autorize o acesso.

### 4.3 Criar conta com e-mail e senha

1. Clique em **Cadastrar-se**.
2. Preencha **E-mail**, **Senha** e **Confirmar senha**.
3. Clique em **Criar conta**.
4. Abra sua caixa de entrada e clique no link do e-mail de confirmação. **A confirmação do e-mail é obrigatória** para usar a conta. (temporariamente, não está obrigatório)
5. Após confirmar, você entra automaticamente.

Se o e-mail de confirmação não chegar, verifique a caixa de spam. Caso o envio de e-mails esteja temporariamente indisponível, o sistema avisa e sugere entrar com SUAP ou Google.

### 4.4 Entrar depois de ter conta

Na tela **Entrar**, digite seu **e-mail** e sua **senha** e clique em **Acessar**. Se usa SUAP ou Google, clique no botão correspondente.

Ao entrar, aparece a mensagem "Bem-vindo(a) à Rede Miradas" e você é levado ao painel adequado: **Painel do Professor** (professores) ou **Painel do Aluno** (demais usuários).

### 4.5 Esqueci minha senha

1. Na tela de login, clique em **Esqueci minha senha?**.
2. Informe seu e-mail e envie.
3. Abra o e-mail recebido, clique no link e cadastre a nova senha.

Por segurança, ao trocar a senha você é desconectado(a) e precisa entrar novamente. Contas SUAP e Google não usam esta opção, pois a senha é a da própria instituição ou do Google.

### 4.6 Sair da conta

Clique em **Sair** no menu e confirme em **Confirmar saída**. Se você ficar sem usar o site, o login permanece ativo por até 14 dias.

## 5. Página inicial — "Comece por aqui"

É a vitrine do projeto e não exige login. Nela você encontra:

- **Banners de destaque** no topo, com botões para as principais áreas do site;
- **Blocos de apresentação** explicando o projeto ("Aprenda. Crie. Conecte.");
- **Galeria de curtas-metragens** em destaque, com link para assistir no YouTube;
- **Chamada final** com um botão para começar (por exemplo, para conhecer as trilhas).

Os textos e imagens desta página são definidos pelos administradores e podem mudar a cada edição do festival.

## 6. Trilhas de aprendizagem

As trilhas são o coração educacional da plataforma: etapas práticas que guiam a equipe da ideia até o curta pronto. Qualquer pessoa pode ler as trilhas; quem está logado também tem o progresso salvo.

### 6.1 As cinco etapas

| Etapa | Tema | Conteúdos principais |
| --- | --- | --- |
| **1** | Inscrição das equipes | Identidade visual; ficha de inscrição |
| **2** | Texto autoral | Conto e crônica: como diferenciar; crônicas finalistas da Olimpíada; exemplos de crônicas |
| **3** | Roteiro | O que é um roteiro e sua estrutura; da ideia à escaleta; formatação padrão de roteiro |
| **4** | Produção e Gravação | Planejamento de filmagem; planos, enquadramentos e movimentos; iluminação básica e captação de áudio |
| **5** | Edição e Finalização | Organização do material bruto; montagem, ritmo e trilha sonora; exportação final do curta |

Cada trilha é dividida em **unidades** com textos, materiais de apoio, referências, exemplos práticos e exercícios.

### 6.2 Como navegar

1. No menu, clique em **Trilhas de aprendizagem**. Na tela de boas-vindas, clique em **Conheça as trilhas**.
2. Na **Visão geral**, veja todas as etapas e seus tópicos.
3. Clique em **Começar** (ou no nome da etapa) para abrir a trilha.
4. Dentro da trilha, percorra as **unidades** em ordem. A unidade atual aparece destacada.
5. Ao terminar, use **Trilha anterior**, **Próxima trilha** ou **Ver todas as trilhas** para continuar. O botão **Voltar para as Trilhas** leva de volta à visão geral.

### 6.3 Continuar de onde parou

Se você está logado(a), o site memoriza a última trilha e unidade que você abriu:

- Na **Visão geral**, aparece o aviso **Continuar de onde parou**, com botão para retomar;
- No **Painel do Aluno**, há o cartão **Continuar de onde você parou** e a lista **Trilhas visitadas recentemente** (até 5);
- Para apagar esse histórico, clique em **Limpar histórico**.

> **Importante:** o progresso é guardado na sessão do seu navegador. Se você trocar de aparelho, limpar os dados do navegador ou ficar muito tempo sem acessar, o histórico pode ser perdido.

## 7. Notícias

A área **Notícias** reúne as novidades do festival.

- **Destaque principal e destaques secundários** ficam no topo da página;
- Abaixo, aparecem as notícias mais recentes e uma grade com as demais;
- Clique em **Carregar mais** (ou role a página) para ver notícias antigas;
- Use a **barra de busca** para procurar por palavras no título, no resumo ou no texto. Se nada for encontrado, o site avisa;
- Clique em uma notícia para ler o texto completo. Ao final, o site sugere até 3 notícias parecidas.

Notícias não exigem login.

## 8. Como tudo começou

Página que conta a história do Miradas: as primeiras edições, os curtas pioneiros e as premiações. É uma página de leitura, aberta a todos.

## 9. Painéis do aluno e do professor

### 9.1 Painel do Aluno

É aberto automaticamente após o login. Contém:

- Cumprimento com seu nome e os botões **Meu Perfil** e **Ver Todas as Trilhas**;
- **Continuar de onde você parou** e **Trilhas visitadas recentemente**;
- Atalhos para **Votação do Júri Popular**, **Notícias e Atualizações** e **Meu Perfil e Selos**.

### 9.2 Painel do Professor

É aberto automaticamente quando o professor entra com a conta SUAP. Traz a mensagem de boas-vindas e os atalhos **Meu perfil** e **Sair**. Os professores também podem usar todas as demais áreas do site (trilhas, notícias, votação e perfil).

## 10. Perfil e selos

### 10.1 Ver seu perfil

Clique em **Meu perfil** no menu. A página mostra foto, banner, nome, data de nascimento, cidade, instituição, redes sociais, biografia, insígnias (selos), curtas favoritos e as produções que você fez.

Na lateral há uma **barra de busca**. Digite pelo menos 2 letras para encontrar:

- **Pessoas** (alunos e professores): clique no resultado para ver o perfil da pessoa, que fica apenas para visualização;
- **Páginas e funções do site**, como Trilhas, Notícias e Votação;
- **Curtas**, que abrem no YouTube.

> Se aparecer o aviso "Perfil disponível só para alunos e professores", significa que sua conta não tem perfil criado. Nesse caso, entre com a conta do SUAP.

### 10.2 Editar seu perfil

1. Em **Meu perfil**, clique em **Editar perfil**.
2. Preencha os campos desejados:
   - **Foto** e **Banner** (imagens);
   - **Biografia** (até 300 caracteres);
   - **Escola/instituição** e **Cidade**;
   - **Data de nascimento**;
   - **Características** (por exemplo: Estudante, Roteirista, Editor(a) de vídeo, Fotógrafo(a), Designer, Ator/Atriz etc.), podendo marcar mais de uma;
   - **Redes sociais**: Instagram, Facebook e VSCO. Basta digitar o @ do perfil (por exemplo, `@maria`) e o link é montado sozinho. Há também um campo para **outro link** (`https://...`).
3. **Curtas favoritos:** marque até **4** curtas e dê de 0 a 5 estrelas para cada um.
4. **Minhas produções:** adicione até **6** curtas que você realizou, informando o **nome**, o **link do YouTube** e o **cartaz** (imagem). Só são aceitos links do YouTube (`youtube.com` ou `youtu.be`). Para remover uma produção, marque a opção de exclusão dela.
5. Clique em salvar. A mensagem "Seu perfil foi atualizado com sucesso!" confirma a alteração.

Se algum campo estiver incorreto, o sistema destaca o problema e não salva até você corrigir.

### 10.3 Selos (conquistas)

Selos são recompensas por participar da Rede Miradas. Ao conquistar um, aparece a janela **Novo selo conquistado!** com o botão **Ver meu perfil**. Os selos ficam na seção **Insígnias** do perfil.

| Selo | Como conquistar |
| --- | --- |
| **A vida É tudo isso** | Fazer o primeiro login na Rede Miradas |
| **Júri Popular** | Votar pela primeira vez no Júri Popular |

Cada selo é concedido uma única vez por pessoa.

## 11. Votação do Júri Popular

A votação permite que o público escolha o curta preferido da edição (3º Miradas · 2026, "Visagens: o fantástico no cotidiano").

### 11.1 Regras

- É preciso **estar logado(a)**;
- Sua conta precisa ter **e-mail cadastrado**;
- É permitido **apenas 1 voto por e-mail**;
- Depois de confirmado, o voto **não pode ser alterado**.

### 11.2 Como votar

1. Entre na sua conta e abra **Votação** (pelo atalho do Painel do Aluno ou pelo rodapé, em **Júri Popular**).
2. Assista aos curtas (cada cartão mostra o cartaz, o título, o grupo e a turma).
3. No curta escolhido, clique em **Votar neste curta**.
4. Na janela de confirmação, confira o curta e o e-mail do voto e clique em **Confirmar voto**. Para desistir, clique em **Voltar**.
5. O site exibe "Seu voto foi registrado com sucesso!" e você ganha o selo **Júri Popular**.

Depois de votar, a página mostra **Voto confirmado** e o curta que você escolheu, marcado como **Seu voto**.

### 11.3 Mensagens possíveis

| Mensagem | O que significa |
| --- | --- |
| **Mostra Competitiva em Preparação / Em breve** | Os curtas ainda não foram liberados para votação |
| **Você já registrou seu voto nesta edição** | Esse e-mail já votou |
| **Sua conta não tem e-mail cadastrado** | Atualize seu cadastro com um e-mail para poder votar |

## 12. Painel administrativo

Esta parte é restrita a quem gerencia o site (superusuários e equipe autorizada).

### 12.1 Como acessar

1. Abra o endereço do site seguido de `/login-superadmin/` (ou use **Acesso Administrativo** no rodapé).
2. Informe **usuário ou e-mail** e **senha** do administrador e clique em **Entrar no Painel**.
3. Quem não é administrador é levado de volta à página inicial com aviso de acesso negado.

O item **Painel Admin** também aparece no menu para quem já está logado como administrador. Para sair, use **Sair** no painel.

### 12.2 O que é possível gerenciar

| Área | O que você faz |
| --- | --- |
| **Banners da tela inicial** (destaques) | Criar, editar, excluir e ativar ou desativar os banners do carrossel principal |
| **Blocos de apresentação** | Gerenciar os blocos de texto explicativos da página inicial |
| **Curtas da tela inicial** | Cadastrar os curtas da galeria (nome, link do YouTube, imagem e ordem) |
| **Textos das seções** | Editar o título, o texto e o botão da seção de curtas, a chamada final e os textos fixos da página "Comece por aqui" |
| **Notícias** | Criar, editar, excluir, publicar ou deixar como rascunho, e definir destaque principal ou secundário |
| **Trilhas de aprendizagem** | Editar o topo da página, o letreiro de destaques, os cartões das etapas (com cores), as unidades, os tópicos e os subtópicos |
| **Votação popular** | Cadastrar os curtas concorrentes, ativar ou desativar, acompanhar o ranking e consultar os últimos votos |
| **Usuários e perfis** | Listar usuários (com filtro por tipo), editar perfis e excluir contas |

### 12.3 Tarefas frequentes

**Acompanhar a apuração**

Em **Votação Popular** você vê o total de votos, a classificação com porcentagens e a lista dos últimos votos registrados (usuário, e-mail, curta e data/hora).

**Esconder um conteúdo sem apagá-lo**

Banners, blocos, curtas, notícias, trilhas e curtas da votação têm a opção de **ativar/desativar**, o que permite tirar o item do ar sem excluí-lo.

> A exclusão de itens e de usuários é definitiva. Confirme antes de excluir.

## 13. Dúvidas e problemas comuns

| Problema | O que fazer |
| --- | --- |
| Não recebi o e-mail de confirmação | Veja a caixa de spam. Se não estiver lá, tente entrar com SUAP ou Google ou tente novamente mais tarde |
| Esqueci a senha | Use **Esqueci minha senha?** na tela de login. Contas SUAP e Google usam a senha da própria instituição ou do Google |
| Não consigo votar | Confirme que está logado(a), que sua conta tem e-mail e que ainda não votou |
| Votei no curta errado | O voto é definitivo e não pode ser alterado |
| Meu histórico de trilhas sumiu | O histórico fica na sessão do navegador; ele se perde ao limpar os dados ou trocar de aparelho |
| Aparece "Perfil disponível só para alunos e professores" | Entre com a conta do SUAP para ter o perfil criado |
| O link do meu curta foi recusado | Somente links do YouTube são aceitos (`youtube.com` ou `youtu.be`) |
| Não consigo escolher mais curtas favoritos | O limite é de 4 favoritos e 6 produções |

Para outros problemas, procure a equipe do projeto pelo item **Contato** no rodapé do site.

## 14. Funcionalidades previstas e ainda não disponíveis

- **Mapa interativo "Conheça as Produtoras"**, com cadastro e portfólio comercial das produtoras;
- **Fóruns de discussão** nos módulos de aprendizagem e fórum exclusivo dos professores;
- **Orientações docentes** exclusivas para professores logados.

Quando essas funcionalidades forem implementadas, este manual será atualizado.

## 15. Informações do projeto

- **Projeto:** Rede Miradas — Projeto Miradas, IFRN Campus São Paulo do Potengi;
- **Equipe:** Ana Júlia Belchior, Danielly Rodrigues e Hemerson Daniel;
- **Orientador:** Prof. Ari Barreto;
- **Cliente:** Julianny Simião;
- **Código-fonte e manual técnico (instalação e execução):** https://github.com/danybarreto2008/Rede-Miradas
