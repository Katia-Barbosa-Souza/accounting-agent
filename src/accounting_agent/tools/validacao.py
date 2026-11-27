from accounting_agent.tools.plano_de_contas import PLANO_DE_CONTAS


def validar_lancamento(partidas: list[dict]) -> list[str]:
    """Valida um lançamento em partidas dobradas. Devolve a lista de erros
    (lista vazia significa lançamento válido)."""
    if not partidas:
        return ["Lançamento sem partidas."]

    erros = []
    total_debito = 0.0
    total_credito = 0.0

    for p in partidas:
        conta = p.get("conta")
        tipo = p.get("tipo")
        valor = p.get("valor")

        if conta not in PLANO_DE_CONTAS:
            erros.append(f"Conta {conta} não existe no plano de contas.")
        if tipo not in ("D", "C"):
            erros.append(f"Tipo inválido na conta {conta}: use 'D' ou 'C'.")
            continue
        if not isinstance(valor, (int, float)) or valor <= 0:
            erros.append(f"Valor inválido na conta {conta}: deve ser maior que zero.")
            continue

        if tipo == "D":
            total_debito += valor
        else:
            total_credito += valor

    if total_debito == 0 or total_credito == 0:
        erros.append("O lançamento precisa ter ao menos um débito e um crédito.")
    elif round(total_debito, 2) != round(total_credito, 2):
        erros.append(
            f"Débitos ({total_debito:.2f}) diferentes de créditos ({total_credito:.2f})."
        )

    return erros