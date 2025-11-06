# 🐍 Trilha Back-End Python - Projeto Django (Educacional)

> **Aviso**: Este repositório é **exclusivamente educacional** e faz parte do evento **Trilha Back‑end Python**. Não utilize em produção.

Este projeto demonstra os fundamentos de um **back‑end com Python usando Django**, cobrindo:
- Estrutura de um projeto Django;
- Criação de *apps* e modelos;
- Cadastro e visualização de dados no **Django Admin**;
- Renderização de páginas e **listagem de postagens**.

---

## 📦 Estrutura real do projeto (do ZIP enviado)

```
mysite/
├── core/
│   ├── admin.py         # Registro do modelo Post no Admin
│   ├── apps.py          # Configuração do app 'core'
│   ├── migrations/      # Migrações do banco (inclui 0001_initial.py)
│   ├── models.py        # Modelo Post(titulo, conteudo)
│   ├── templates/
│   │   └── core/
│   │       └── lista_posts.html  # Template da lista de postagens
│   ├── tests.py
│   └── views.py         # home() e listar_posts()
├── mysite/
│   ├── settings.py      # 'core' em INSTALLED_APPS; TEMPLATES com APP_DIRS=True
│   ├── urls.py          # Rotas: /, /posts/, /admin/
│   ├── asgi.py | wsgi.py
│   └── __init__.py
├── manage.py
├── db.sqlite3
└── requirements.txt
```

---

## 🧰 Tecnologias e Ferramentas

- **Python 3.12+**
- **Django 5.2.8**
- **SQLite (padrão para desenvolvimento)**
- **Django Admin** para inserção/gestão de dados

> Dependências listadas em `requirements.txt` (Django 5.2.8, asgiref, tzdata, sqlparse).

---

## 🚀 Como rodar localmente

1. **Clone** o repositório e entre na pasta do projeto `mysite/`:
   ```bash
   git clone <URL-do-repo>
   cd mysite
   ```

2. **(Opcional, recomendado)** Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   # Linux/macOS
   source venv/bin/activate
   # Windows PowerShell
   venv/scripts/activate
   ```

3. **Instale as dependências** (via pip):
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrações** do banco:
   ```bash
   python manage.py migrate
   ```

5. **Crie um superusuário** para acessar o Admin:
   ```bash
   python manage.py createsuperuser
   ```

6. **Suba o servidor** de desenvolvimento:
   ```bash
   python manage.py runserver
   ```

7. Acesse no navegador:
   - Página inicial (mensagem): **http://localhost:8000/**
   - Listagem de postagens: **http://localhost:8000/posts/**
   - Painel Admin: **http://localhost:8000/admin/**

---

## 🗂️ App principal: `core`

### Modelo (`core/models.py`)
```python
class Post(models.Model):
    titulo = models.CharField(max_length=100)
    conteudo = models.TextField()

    def __str__(self):
        return self.titulo
```
- **Post** possui os campos `titulo` e `conteudo`.
- O método `__str__` exibe o título no Admin e em representações de objetos.

### Admin (`core/admin.py`)
```python
from django.contrib import admin
from .models import Post

admin.site.register(Post)
```
- Registra o modelo **Post** no **Django Admin** para criação/edição/remoção via interface web.

### Views (`core/views.py`)
```python
def home(request):
    return HttpResponse("<h1>Bem-vindo ao meu primeiro projeto Django!</h1>")

def listar_posts(request):
    posts = Post.objects.all()
    return render(request, 'core/lista_posts.html', {'posts': posts})
```
- **home**: retorna uma mensagem simples (HTML).
- **listar_posts**: busca todos os posts e renderiza no template `core/lista_posts.html`.

### Templates (`core/templates/core/lista_posts.html`)
Renderiza a lista de postagens:
```html
{% for post in posts %}
  <article>
    <h2>{{ post.titulo }}</h2>
    <p>{{ post.conteudo }}</p>
  </article>
{% empty %}
  <p>Nenhuma postagem encontrada.</p>
{% endfor %}
```

### Rotas (`mysite/urls.py`)
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),            # Página inicial
    path('posts/', listar_posts),  # Lista de postagens
]
```

---

## 🧑‍💻 Fluxo rápido para testar

1. Acesse **/admin** com o superusuário criado e **cadastre alguns Posts** (título + conteúdo).
2. Visite **/posts** para ver a listagem renderizada no template.
3. Ajuste e experimente:
   - Mude o `ordering` (em `Meta`) do modelo,
   - Adicione campos (`created_at`/`updated_at`),
   - Crie uma view de **detalhe**: `/posts/<id>/`.

---

## 🔧 Configurações relevantes (`mysite/settings.py`)

- `INSTALLED_APPS` inclui `'core'` (app principal do exemplo).
- `TEMPLATES.APP_DIRS = True` permite que o Django procure templates dentro de `app/templates`.
- `TIME_ZONE = 'UTC'` (ajuste para `'America/Sao_Paulo'` se desejar datas/horários locais).
- `DEBUG = True` (não usar em produção).

Para usar **fuso horário brasileiro**:
```python
TIME_ZONE = 'America/Sao_Paulo'
USE_TZ = True
```

---

## 🧭 Objetivos de Aprendizagem (Trilha Back‑end Python)

- Compreender a **estrutura de projetos Django**;
- Criar **modelos**, **migrations** e operar o **Admin**;
- Construir **views** e **templates** para listar dados;
- Mapear **URLs** e organizar **apps** dentro do projeto;
- Preparar o terreno para evoluir para **APIs REST** (Django REST Framework) em etapas futuras da trilha.

> Este repositório é parte oficial do evento **Trilha Back‑end Python** e destina-se a prática guiada no evento.

---

## 🧱 Próximos Passos Sugeridos
- Adicionar campos: `created_at`, `updated_at` com `auto_now_add/auto_now`;
- Criar rota de **detalhe** de post (`/posts/<int:id>/`);
- Paginar a listagem;
- Aplicar **Django Messages** para feedbacks;
- Adicionar testes básicos em `core/tests.py`.

---

## ❓ Solução de Problemas

- **Template não encontrado:** verifique o caminho `core/templates/core/lista_posts.html` e o nome usado em `render(...)`.
- **Admin sem o modelo Post:** confirme o `admin.site.register(Post)` e se `'core'` está em `INSTALLED_APPS`.
- **Erro de migração:** rode `python manage.py makemigrations` e `python manage.py migrate`.
- **Sem posts em /posts:** cadastre itens no **/admin**.

---

## 👤 Autor
Material educacional mantido por **Bruno Saldanha Marinho** — Professor e Desenvolvedor Full‑Stack Python.  
Evento: **Trilha Back‑end Python**.
