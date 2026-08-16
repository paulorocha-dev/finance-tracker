# Finance Tracker

> 🚧 Projeto em construção — Etapa 1/12 concluída (estrutura + Docker Compose).

Aplicação full stack de gestão financeira pessoal: contas, categorias e
transações, com relatórios e autenticação JWT com controle por papéis
(roles).

## Stack

- **Backend:** FastAPI + PostgreSQL + SQLAlchemy + Alembic + JWT
- **Frontend:** Next.js + TypeScript (em breve)
- **Infra:** Docker Compose, GitHub Actions (CI/CD), deploy no Render + Vercel

## Como rodar localmente

```bash
# 1. Clone o repositório
git clone <seu-repo>
cd finance-tracker

# 2. Configure as variáveis de ambiente do backend
cp backend/.env.example backend/.env
# edite backend/.env e gere uma SECRET_KEY com: openssl rand -hex 32

# 3. Suba tudo com Docker Compose
docker compose up --build
```

- API: http://localhost:8000
- Documentação interativa (Swagger): http://localhost:8000/docs
- Frontend: http://localhost:3000 (a partir da etapa 7)

## Status do desenvolvimento

- [x] Estrutura do projeto + Docker Compose
- [ ] Modelos de banco de dados + migrations
- [ ] Autenticação JWT + roles
- [ ] Endpoints CRUD (contas, categorias, transações)
- [ ] Endpoint de relatórios
- [ ] Testes automatizados (backend)
- [ ] Frontend Next.js
- [ ] Testes automatizados (frontend)
- [ ] CI/CD com GitHub Actions
- [ ] Deploy em produção
