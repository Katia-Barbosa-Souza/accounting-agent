from langchain_core.tools import tool

PLANO_DE_CONTAS = {
    "1.1.1": {"conta": "Caixa", "grupo": "Ativo"},
    "1.1.2": {"conta": "Bancos conta movimento", "grupo": "Ativo"},
    "1.1.3": {"conta": "Clientes (duplicatas a receber)", "grupo": "Ativo"},
    "2.1.1": {"conta": "Fornecedores", "grupo": "Passivo"},
    "3.1.1": {"conta": "Receita de serviços", "grupo": "Receita"},
    "4.1.1": {"conta": "Despesa com material de escritório", "grupo": "Despesa"},
    "4.1.2": {"conta": "Despesa com aluguel", "grupo": "Despesa"},
}


@tool
def consultar_plano_de_contas(termo: str = "") -> str:
    """Consulta o plano de contas. Recebe um termo (parte do nome da conta ou do
    grupo, como 'aluguel', 'banco' ou 'Despesa') e devolve as contas que casam,
    com código, nome e grupo. Com o termo vazio, devolve o plano inteiro."""
    termo = termo.strip().lower()
    achadas = [
        f"{codigo} | {dados['conta']} | {dados['grupo']}"
        for codigo, dados in PLANO_DE_CONTAS.items()
        if not termo
        or termo in dados["conta"].lower()
        or termo in dados["grupo"].lower()
    ]
    if not achadas:
        return f"Nenhuma conta encontrada para '{termo}'. Tente outro termo ou deixe vazio."
    return "\n".join(achadas)