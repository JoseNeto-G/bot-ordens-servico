"""
Respostas automaticas simples por palavra-chave.

Serve como uma base generica de atendimento - pode ser adaptada para
qualquer negocio, bastando trocar o conteudo deste dicionario.
"""

FAQ = [
    (
        ["horario", "atendimento", "funciona"],
        "Nosso atendimento e de segunda a sexta, das 8h as 18h.",
    ),
    (
        ["endereco", "onde fica", "localizacao"],
        "Atendemos toda a regiao - envie sua cidade que confirmamos a cobertura.",
    ),
    (
        ["orcamento", "preco", "valor", "quanto custa"],
        "Cada servico tem um orcamento proprio. Me conte o que voce precisa "
        "que te ajudo a direcionar.",
    ),
    (
        ["abrir", "nova ordem", "solicitar servico"],
        "Para abrir uma nova ordem de servico, fale com nosso atendimento por "
        "telefone ou peca para um de nossos tecnicos registrar no sistema.",
    ),
]


def match_faq(text):
    text = text.lower()
    for keywords, answer in FAQ:
        if any(keyword in text for keyword in keywords):
            return answer
    return None
