import re

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent.llm.client import get_llm

PROMPT = ChatPromptTemplate.from_messages(
    [
            (
            "system",
            "Você planeja o trabalho de um agente contábil. Dada uma operação em "
            "texto livre, escreva o plano como uma lista numerada de 3 a 5 etapas "
            "curtas, uma por linha, no formato '1. etapa'. Cada etapa é uma frase "
            "em português que diz o que fazer, sem código e sem chamadas de função. "
            "Não escreva mais nada além da lista. O agente tem duas ferramentas: "
            "uma consulta o plano de contas por termo e devolve os códigos das "
            "contas; a outra registra o lançamento e já faz a validação, e recebe "
            "os códigos das contas de débito e crédito (nunca os nomes), o valor, "
            "o histórico e uma justificativa. O plano deve consultar o plano de "
            "contas antes de escolher as contas e terminar registrando o "
            "lançamento. Não crie etapa separada de validação. Não invente códigos "
            "de conta e não execute nada, só planeje.",
        ),
        ("human", "Operação: {operacao}"),
    ]
)


def gerar_plano(operacao: str) -> list[str]:
    resposta = (PROMPT | get_llm()).invoke({"operacao": operacao})
    etapas = []
    for linha in resposta.content.splitlines():
        achou = re.match(r"^\s*\d+[.)]\s*(.+)$", linha)
        if achou:
            etapas.append(achou.group(1).strip())
    if not etapas:
        raise ValueError(f"O modelo não devolveu um plano numerado:\n{resposta.content}")
    return etapas


if __name__ == "__main__":
    texto = (
        "Pagamento do aluguel do escritório referente a novembro de 2026, "
        "no valor de R$ 2.500,00, por transferência bancária."
    )
    for i, etapa in enumerate(gerar_plano(texto), start=1):
        print(f"{i}. {etapa}")