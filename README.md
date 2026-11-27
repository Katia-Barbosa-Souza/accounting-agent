# AccountingAgent

Agente de IA que recebe uma operação contábil em texto livre, monta um plano,
executa com ferramentas (function calling) e entrega um lançamento em partidas
dobradas, validado por código. Projeto do curso Engenharia de Agentes em Produção
(I2A2 Brasil), Desafio do Ciclo 1, versão 0.4.

## Como funciona

1. O planner (`agents/planner.py`) gera o plano em lista numerada.
2. O agente (`agents/accounting_agent.py`) roda um loop com limite de iterações.
3. Duas ferramentas por function calling: `consultar_plano_de_contas` e
   `registrar_lancamento`.
4. A validação (`tools/validacao.py`) é código determinístico: contas existem no
   plano e débitos são iguais a créditos.

O loop termina quando o lançamento é registrado, quando o modelo para de pedir
ferramentas ou quando o limite de iterações (`MAX_ITERACOES`) é atingido.

## Como executar

1. Criar e ativar o ambiente virtual (Python 3.11 ou mais novo):

       python -m venv .venv
       .venv\Scripts\activate

2. Instalar o projeto:

       pip install -e ".[dev]"

3. Configurar o `.env`: copiar `.env.example` para `.env` e preencher
   `LLM_API_KEY`. O arquivo `.env` não vai para o GitHub.

4. Rodar uma operação (A, B ou C):

       python -m accounting_agent.main A

5. Rodar os testes:

       pytest

## Evidências

Logs de execução em `docs/`.

## Licença

MIT.