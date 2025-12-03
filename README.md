# Música do Dia

Aplicação Django que permite registrar qual foi a música favorita em cada dia do calendário. A busca e seleção das faixas é feita diretamente no catálogo do Spotify.

## Pré-requisitos

- Python 3.10+
- Pipenv ou pip para instalar as dependências listadas em `requirements.txt`
- Credenciais de uma aplicação Spotify (Client ID e Client Secret)

## Configuração

1. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

2. Copie o arquivo `.env.example` para `.env` e preencha com suas credenciais do Spotify. Exemplo:

   ```
   DJANGO_DEBUG=1
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   DJANGO_CSRF_TRUSTED_ORIGINS=https://localhost
   SPOTIFY_CLIENT_ID=seu_client_id
   SPOTIFY_CLIENT_SECRET=seu_client_secret
   ```

3. Aplique as migrações:

   ```bash
   python manage.py migrate
   ```

4. Execute o servidor local:

   ```bash
   python manage.py runserver
   ```

5. Acesse `http://localhost:8000` para abrir o calendário, escolher um dia e registrar sua música do Spotify.

## Deploy no PythonAnywhere

1. Crie um novo app no PythonAnywhere (versão Python 3.10) e envie os arquivos do projeto.
2. No painel **Web**, ajuste o caminho do código-fonte e a variável `WSGI` para apontar para `musica_do_dia/wsgi.py`.
3. Faça upload do arquivo `.env` (baseado em `.env.example`) para a pasta do projeto no PythonAnywhere e atualize-o com:
   ```
   DJANGO_DEBUG=0
   DJANGO_ALLOWED_HOSTS=seuusuario.pythonanywhere.com
   DJANGO_CSRF_TRUSTED_ORIGINS=https://seuusuario.pythonanywhere.com
   SPOTIFY_CLIENT_ID=...
   SPOTIFY_CLIENT_SECRET=...
   ```
4. No console Bash do PythonAnywhere, instale as dependências e execute:

   ```bash
   pip install -r requirements.txt --user
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

5. Configure a seção **Static files** para apontar `/static/` para a pasta `staticfiles` gerada pelo `collectstatic` e `/assets/` (ou similar) para a pasta `static` do projeto se quiser servir os arquivos de desenvolvimento diretamente.
6. Recarregue a aplicação no painel Web para aplicar as mudanças.

## Funcionalidades

- Calendário mensal com destaque para os dias já preenchidos
- Seleção de qualquer data para visualizar ou atualizar a música cadastrada
- Busca ao vivo no Spotify (com pré-visualização em áudio quando disponível)
- Salvamento da música escolhida por dia, com link direto para ouvir no Spotify
