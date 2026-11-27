import sys

from accounting_agent.agents.accounting_agent import executar

OPERACOES = {
    "A": "Pagamento do aluguel do escritório referente a novembro de 2026, no valor de R$ 2.500,00, por transferência bancária.",
    "B": "Compra de material de escritório à vista, no valor de R$ 480,00, paga em dinheiro.",
    "C": "Recebimento de R$ 1.200,00 de um cliente, referente a uma duplicata, depositado na conta bancária.",
}

if __name__ == "__main__":
    chave = sys.argv[1].upper() if len(sys.argv) > 1 else "A"
    resultado = executar(OPERACOES[chave])
    print(f"[RESULTADO FINAL] {resultado}")