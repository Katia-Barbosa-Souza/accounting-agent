import json

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from accounting_agent.agents.planner import gerar_plano
from accounting_agent.config import get_settings
from accounting_agent.llm.client import get_llm
from accounting_agent.tools.lancamento import registrar_lancamento
from accounting_agent.tools.plano_de_contas import consultar_plano_de_contas

FERRAMENTAS = {t.name: t for t in (consultar_plano_de_contas, registrar_lancamento)}

INSTRUCOES = (
    "Você é um agente contábil. Resolva a operação seguindo o plano abaixo. "
    "Use consultar_plano_de_contas para descobrir os códigos das contas e "
    "registrar_lancamento para registrar o lançamento. Use sempre os códigos "
    "devolvidos pela consulta (como 4.1.2), nunca os nomes e nunca códigos "
    "inventados. O histórico e a justificativa devem ser frases curtas em "
    "português. Se o lançamento for rejeitado, leia o motivo, corrija e tente "
    "de novo. Se não conseguir resolver, diga claramente o motivo.\n\nPlano:\n{plano}"
)


def executar(operacao: str) -> dict:
    limite = get_settings().max_iteracoes
    print(f"[OPERACAO] {operacao}")

    plano = gerar_plano(operacao)
    for i, etapa in enumerate(plano, start=1):
        print(f"[PLANO] {i}. {etapa}")

    llm = get_llm().bind_tools(list(FERRAMENTAS.values()))
    mensagens = [
        SystemMessage(content=INSTRUCOES.format(plano="\n".join(plano))),
        HumanMessage(content=operacao),
    ]

    for iteracao in range(1, limite + 1):
        print(f"[ITERACAO] {iteracao}/{limite}")
        try:
            resposta = llm.invoke(mensagens)
        except Exception as erro:
            print(f"[ERRO LLM] {erro}")
            continue
        mensagens.append(resposta)

        if not resposta.tool_calls:
            print(f"[FIM] o modelo encerrou sem registrar lançamento: {resposta.content}")
            return {"status": "sem_lancamento", "mensagem": resposta.content}

        for chamada in resposta.tool_calls:
            nome, args = chamada["name"], chamada["args"]
            print(f"[FERRAMENTA] {nome} {args}")
            ferramenta = FERRAMENTAS.get(nome)
            if ferramenta is None:
                resultado = f"ERRO: a ferramenta {nome} não existe."
            else:
                try:
                    resultado = str(ferramenta.invoke(args))
                except Exception as erro:
                    resultado = f"ERRO ao executar {nome}: {erro}"
            print(f"[RESULTADO] {resultado}")
            mensagens.append(ToolMessage(content=resultado, tool_call_id=chamada["id"]))

            if resultado.startswith("LANÇAMENTO REGISTRADO"):
                print("[FIM] lançamento registrado e validado")
                return {
                    "status": "ok",
                    "lancamento": json.loads(resultado.split(": ", 1)[1]),
                }

    print("[FIM] limite de iterações atingido sem lançamento válido")
    return {"status": "limite", "mensagem": f"Sem lançamento válido em {limite} iterações."}