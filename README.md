# ExoApi

API de gerenciamento de projetos desenvolvida em Python com FastAPI e SQL Server.

## Tecnologias

- Python 3.10+
- FastAPI
- SQL Server Express (pyodbc)
- JWT (PyJWT) para autenticação
- bcrypt para hash de senhas

## Como executar

1. Instale as dependências:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Execute o script `database/schema.sql` no SQL Server Management Studio ou no Azure Data Studio.

3. Copie `.env.example` para `.env` e preencha as variáveis:
   - `DB_CONNECTION_STRING`: conexão com o SQL Server
   - `JWT_KEY`: chave secreta com pelo menos 32 caracteres
   - `SEED_ADMIN_EMAIL` e `SEED_ADMIN_SENHA`: credenciais do administrador inicial

4. Inicie a API:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Acesse a documentação Swagger em http://127.0.0.1:8000/docs

## Perfis de acesso

- **User:** consulta, cadastra e atualiza projetos.
- **Admin:** além das operações acima, pode excluir projetos.

## Estrutura

- `app/routers`: rotas HTTP
- `app/services`: regras de negócio
- `app/repositories`: acesso ao banco de dados
- `app/schemas.py`: validação de dados
- `app/security.py`: hash de senhas e tokens JWT