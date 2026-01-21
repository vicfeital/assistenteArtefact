from __future__ import annotations

import re

from assistente.calculator import avaliar_expressao, ErroExpressao
from assistente.llm import responder_geral, converter_para_expressao
from assistente.normalizacao import (
    parece_matematica,
    normalizar_pergunta_matematica,
    extrair_expressao_simples,
)


def rotear_pergunta(pergunta: str) -> str:
    # logica bem direta: tenta conta primeiro, senao llm
    if parece_matematica(pergunta):
        expr = normalizar_pergunta_matematica(pergunta)
        expr = extrair_expressao_simples(expr) or expr

        try:
            valor = avaliar_expressao(expr)
            return _formatar_resposta_conta(pergunta, expr, valor)
        except ErroExpressao:
            # se falhou, pede pro llm "traduzir" pra expressao e tenta dnv
            try:
                expr_llm = converter_para_expressao(pergunta)
                valor = avaliar_expressao(expr_llm)
                return _formatar_resposta_conta(pergunta, expr_llm, valor)
            except Exception:
                # ultimo recurso: responde como texto msm
                return responder_geral(pergunta)

    # nao parece conta -> vai direto
    return responder_geral(pergunta)


def _formatar_resposta_conta(pergunta: str, expr: str, valor: float) -> str:
    # sem invencao de moda victoria pf
    valor_str = _formatar_numero_ptbr(valor)
    expr_limpa = _limpar_espacos(expr)
    return f"{valor_str}\n(expressao: {expr_limpa})"


def _formatar_numero_ptbr(valor: float) -> str:
    # se for tipo 10.0, mostra 10
    if float(valor).is_integer():
        return str(int(valor))

    # senao mostra com algumas casas, e troca ponto por virgula
    s = f"{valor:.10f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _limpar_espacos(expr: str) -> str:
    return re.sub(r"\s+", " ", expr).strip()


# ideia
# - manter um confidence score' e so chamar llm se passar de x
# - aqui ficou como: --- pareceu? tenta. se der ruim, fallback e eh isso ai
