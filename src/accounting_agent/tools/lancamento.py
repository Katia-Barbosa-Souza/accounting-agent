import json

from langchain_core.tools import tool

from accounting_agent.tools.plano_de_contas import PLANO_DE_CONTAS
from accounting_agent.tools.validacao import validar_lancamento

LANCAMENTOS: list[dict] = []


@tool
def registrar_lancamento(
    conta_debito: str,
    conta_credito: str,
    valor: float,
    historico: str,
    justificativa: str,
) -> str:
    """Registra um lançamento contábil em partidas dobradas. Recebe o código da
    conta a debitar, o código da conta a creditar (ambos do plano de contas, como
    '4.1.2'), o valor em reais, o histórico da operação e uma justificativa curta
    da escolha das contas. Valida o lançamento e devolve o resultado. Se houver
    erro, devolve a lista de problemas para você corrigir e tentar de novo."""
    partidas = [
        {"conta": conta_debito, "tipo": "D", "valor": valor},
        {"conta": conta_credito, "tipo": "C", "valor": valor},
    ]
    erros = validar_lancamento(partidas)
    if erros:
        return "LANÇAMENTO REJEITADO: " + " | ".join(erros)

    lancamento = {
        "debito": {
            "conta": conta_debito,
            "nome": PLANO_DE_CONTAS[conta_debito]["conta"],
        },
        "credito": {
            "conta": conta_credito,
            "nome": PLANO_DE_CONTAS[conta_credito]["conta"],
        },
        "valor": round(valor, 2),
        "historico": historico,
        "justificativa": justificativa,
    }
    LANCAMENTOS.append(lancamento)
    return "LANÇAMENTO REGISTRADO: " + json.dumps(lancamento, ensure_ascii=False)