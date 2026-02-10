# Auth API (FastAPI + JWT)

API de autenticação com cadastro, login e proteção de rotas usando JWT (OAuth2 password flow).

## Stack

- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Passlib (bcrypt)
- python-jose (JWT)
- python-multipart (Form data)
- Uvicorn

## Funcionalidades

- Cadastro de usuário com senha criptografada (bcrypt)
- Login com validação de credenciais
- Geração de token JWT
- Rotas protegidas com OAuth2 Bearer Token
- Endpoint `/auth/me` para usuário autenticado

## Como rodar

```bash
py -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
