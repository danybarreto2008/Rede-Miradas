<div align="center">

<img src="rede_miradas/static/rede_miradas/img/logo.png" alt="Logo Rede Miradas" width="320"/>

</div>

## Sobre o projeto

A **Rede Miradas** é uma plataforma digital desenvolvida para o **Projeto Miradas — Festival de Curtas-Metragens**, do IFRN Campus São Paulo do Potengi. O sistema tem como objetivo ampliar o acesso à aprendizagem e à produção audiovisual, reunindo em um único ambiente recursos voltados à formação, interação e divulgação do cinema produzido no contexto escolar.

A plataforma disponibiliza **trilhas de aprendizagem, conteúdos sobre produção audiovisual, notícias, perfis de realizadores, sistema de selos e votação do Júri Popular**, conectando estudantes, professores e profissionais do setor.

<div align="center">

<img src="rede_miradas/static/rede_miradas/img/demonstracoes.png" alt="Página inicial da Rede Miradas" width="800"/>

</div>

---

## Tecnologias Utilizadas

<div align="left">

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="30" title="Python"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/django/django-plain.svg" width="30" title="Django"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg" width="30" title="HTML5"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg" width="30" title="CSS3"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" width="30" title="JavaScript"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bootstrap/bootstrap-original.svg" width="30" title="Bootstrap"/>
&nbsp;&nbsp;
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg" width="30" title="MySQL"/>

</div>

---

## 📋 Manual Técnico — Pré-requisitos

Para executar o projeto em uma instalação limpa, certifique-se de possuir:
- [Python 3.12+](https://www.python.org/) *(obrigatório para o Django 6.1)*
- [Git](https://git-scm.com/)
- *(Opcional)* Servidor [MySQL](https://dev.mysql.com/downloads/mysql/) / MariaDB — por padrão o ambiente local utiliza **SQLite** automaticamente, sem exigir configuração extra.

---

## Guia de Instalação e Execução

### 1. Clonar o repositório
```bash
git clone https://github.com/danybarreto2008/Rede-Miradas.git
cd Rede-Miradas
```

### 2. Criar e ativar o ambiente virtual (`venv`)

**No Windows (PowerShell / CMD):**
```bash
python -m venv venv
venv\Scripts\activate
```

**No Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```
*(Caso queira rodar localmente com **MySQL** em vez de SQLite, instale também o driver `pip install mysqlclient` ou use `pip install -r requirements-prod.txt`.)*

### 4. Configurar as variáveis de ambiente (`.env`)
Crie um arquivo `.env` na raiz do projeto a partir do modelo `.env.example`:

**No Windows:**
```bash
copy .env.example .env
```

**No Linux / macOS:**
```bash
cp .env.example .env
```

Configuração mínima para rodar localmente com **SQLite** (padrão):
```env
SECRET_KEY=gere-uma-chave-secreta-aleatoria-aqui
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

> **Opcional — Usando MySQL em vez de SQLite:**  
> Crie o banco no MySQL:
> ```sql
> CREATE DATABASE rede_miradas CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
> ```
> E adicione no `.env` (`localhost:3306`):
> ```env
> DB_ENGINE=mysql
> DB_NAME=rede_miradas
> DB_USER=root
> DB_PASSWORD=sua_senha
> ```
>
> **Opcional — E-mail e Login Social (SUAP / Google):**  
> Sem preencher `EMAIL_HOST_PASSWORD`, os e-mails são exibidos apenas no terminal (modo desenvolvimento). As chaves `SUAP_CLIENT_ID` / `SUAP_CLIENT_SECRET` e `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` só são necessárias se você for testar o login via OAuth; o login por e-mail/senha e o painel admin funcionam sem elas.

### 5. Executar as migrações do banco de dados
```bash
python manage.py migrate
```

### 6. Popular as Trilhas de Aprendizagem iniciais (recomendado)
```bash
python manage.py popular_trilhas
```

### 7. Criar superusuário administrador (opcional)
```bash
python manage.py createsuperuser
```

### 8. Validar e iniciar o servidor local
```bash
python manage.py check
python manage.py runserver
```

Acesse no navegador:
- **Site principal:** http://127.0.0.1:8000/
- **Painel administrativo da Rede Miradas:** http://127.0.0.1:8000/login-superadmin/
- **Django Admin padrão:** http://127.0.0.1:8000/admin/

*(Para rodar a suíte de testes automatizados: `python manage.py test`)*

---

## 📁 Estrutura de Pastas e Documentação

```text
Rede-Miradas/
├── config/               # Configurações globais do Django (settings.py, urls.py, wsgi.py)
├── docs/                 # Documentação técnica, diagramas e protótipos
├── rede_miradas/         # App principal (models, views, adapters, templates, static, migrations)
├── .env.example          # Modelo de variáveis de ambiente
├── manage.py             # Gerenciador de comandos Django
├── requirements.txt      # Dependências para desenvolvimento
├── requirements-prod.txt # Dependências para produção (Gunicorn + MySQL)
└── README.md             # Manual técnico do projeto
```

* **Documentação / GitHub Pages:** https://danybarreto2008.github.io/Rede-Miradas/

---

## 👥 Integrantes
• **[Ana Júlia Belchior](https://github.com/ajbelchior)**<br>
• **[Danielly Rodrigues](https://github.com/danybarreto2008)**<br>
• **[Hemerson Daniel](https://github.com/ohemesx)**

