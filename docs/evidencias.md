# Evidências da API ExoApi

Este documento relaciona cada requisito da atividade com o arquivo do código que o atende e com a evidência que comprova o funcionamento.

Para executar o projeto, consulte o `README.md`. A documentação interativa do Swagger fica em `http://127.0.0.1:8000/docs` quando a API está em execução. O arquivo `docs/openapi.json` contém a especificação exportada.

## Requisitos

| # | Requisito | Onde está no código | Evidência |
|---|---|---|---|
| 1 | Configurar o ambiente de desenvolvimento e o banco de dados | `requirements.txt`, `database/schema.sql`, `app/config.py`, `.env.example` | Script `schema.sql` executado no SSMS com as tabelas `Usuarios` e `Projetos` criadas |
| 2 | Desenvolver a API em arquitetura em camadas | `app/routers/` (rotas), `app/services/` (regras), `app/repositories/` (banco), `app/schemas.py` (validação) | Estrutura de pastas do repositório |
| 3 | Cadastro, consulta, alteração e exclusão de projetos com métodos GET, POST, PUT e DELETE | `app/routers/projetos.py` | `03_listar.png` (GET), testes de POST 201, PUT 204 e DELETE 204 registrados em `docs/openapi.json` |
| 4 | Mensagens de sucesso e erro com códigos HTTP adequados | `app/routers/auth.py`, `app/routers/projetos.py` (parâmetro `responses`) | `06_documentacao_delete.png` (códigos 204, 401, 403, 404 documentados) |
| 5 | Lançamento, captura e tratamento de exceções | `app/exceptions.py`, `app/main.py` (tratadores globais) | `04_sem_token.png` (401 com mensagem padronizada) e `05_excluir_403.png` (403 com mensagem padronizada) |
| 6 | Autenticação e autorização restringindo recursos | `app/security.py` (JWT), `app/dependencies.py` (`get_usuario_atual` e `exigir_admin`), `app/routers/projetos.py` | `02_authorize.png` (token aplicado), `04_sem_token.png` (401 sem token), `05_excluir_403.png` (403 para usuário comum) |
| 7 | Exclusão restrita a usuários autenticados e autorizados | `app/routers/projetos.py` (rota DELETE com `exigir_admin`) | `05_excluir_403.png` (usuário comum bloqueado) e `05b_token_expirado.png` (token inválido recusado) |
| 8 | Documentação com Swagger: endpoints, métodos, parâmetros, requisições, respostas e códigos | `app/main.py` (configuração do Swagger), parâmetro `responses` nas rotas | `01_login.png`, `06_documentacao_delete.png` e `docs/openapi.json` |
| 9 | Código organizado, com sintaxe e semântica adequadas | Todo o projeto; `schemas.py` para validação e `.gitignore` para arquivos sensíveis | Repositório público no GitHub, sem `.env` versionado |

## Controles de segurança

- **Senhas:** armazenadas como hash bcrypt (`app/security.py`), nunca em texto puro.
- **Chave JWT e senha do administrador:** lidas do arquivo `.env`, que não é enviado ao GitHub (`.gitignore`).
- **Consultas SQL:** todas usam parâmetros `?` (`app/repositories/`), o que evita SQL Injection.
- **Mensagem de login genérica:** não revela se o e-mail está cadastrado (`app/services/auth_service.py`).
- **Erros internos:** o cliente recebe mensagem genérica; o detalhe técnico vai só para o log (`app/main.py`).
- **Perfis:** usuários comuns são criados com perfil `User`; apenas o administrador inicial tem perfil `Admin`.

## Como reproduzir os testes

1. Execute o `database/schema.sql` no SQL Server.
2. Copie `.env.example` para `.env` e preencha os valores.
3. Inicie a API com `uvicorn app.main:app --reload`.
4. Acesse `http://127.0.0.1:8000/docs` e siga a sequência: login, Authorize, criação, listagem, atualização, exclusão e tentativa de exclusão com usuário comum.