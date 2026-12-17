
# SurfAI - Backend

API desenvolvida para o projeto de Trabalho de
Conclusão de Curso (TCC) de Análise e Desenvolvimento
de Sistemas da FATEC Praia Grande.

## Desenvolvedoras

- Maria Flavia
- Vitória Evangelista Santos

## Tecnologias utilizadas

- Python 3.14.11
- FastAPI
- Uvicorn
- Pydantic

## Configuração do ambiente (Windows - CMD)

Criação do ambiente virtual:

    python -m venv .venv

Ativação do ambiente virtual:

    .venv\Scripts\activate.bat

Instalação das dependências:

    pip install -r requirements.txt

Execução do servidor:

    python -m uvicorn app.main:app --reload

## Endpoints

- GET /health - Verificação de funcionamento da API.
- GET /docs - Documentação interativa Swagger.

## Versão atual

0.1.0 - Configuração inicial do backend.
# Backend

Esta pasta reúne o desenvolvimento do servidor, das APIs e das regras de negócio do SurfAI.

Será responsável pela comunicação entre as interfaces, o banco de dados e os demais serviços da plataforma.
