from accounting_agent.tools.validacao import validar_lancamento


def test_lancamento_valido():
    partidas = [
        {"conta": "4.1.2", "tipo": "D", "valor": 2500.00},
        {"conta": "1.1.2", "tipo": "C", "valor": 2500.00},
    ]
    assert validar_lancamento(partidas) == []


def test_debito_diferente_de_credito():
    partidas = [
        {"conta": "4.1.2", "tipo": "D", "valor": 2500.00},
        {"conta": "1.1.2", "tipo": "C", "valor": 2000.00},
    ]
    erros = validar_lancamento(partidas)
    assert any("diferentes" in e for e in erros)


def test_conta_inexistente():
    partidas = [
        {"conta": "6205", "tipo": "D", "valor": 480.00},
        {"conta": "1.1.1", "tipo": "C", "valor": 480.00},
    ]
    erros = validar_lancamento(partidas)
    assert any("não existe" in e for e in erros)