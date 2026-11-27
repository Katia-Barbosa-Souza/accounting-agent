# AccountingAgent

Agente de IA que recebe uma operação contábil em texto livre, monta um plano,
executa com ferramentas (function calling) e entrega um lançamento em partidas
dobradas. Projeto do curso Engenharia de Agentes em Produção (I2A2 Brasil).

Status: em construção (versão 0.4, Desafio do Ciclo 1).

## Como executar

1. Criar e ativar o ambiente virtual:

       python -m venv .venv
       .venv\Scripts\activate

2. Instalar o projeto:

       pip install -e ".[dev]"

3. Configurar a chave de API: copiar `.env.example` para `.env` e preencher
   `LLM_API_KEY`. O arquivo `.env` não vai para o GitHub.

## Licença

MIT.