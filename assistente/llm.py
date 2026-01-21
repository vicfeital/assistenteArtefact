from __future__ import annotations

import os
import re
from typing import Optional

from anthropic import Anthropic
from anthropic import APIConnectionError, AuthenticationError, RateLimitError


_CLIENTE: Optional[Anthropic] = None


def _cliente() -> Anthropic:
    global _CLIENTE
    if _CLIENTE is None:
        _CLIENTE = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    return _CLIENTE


def responder_geral(pergunta: str) -> str:
    modelo = os.getenv("CLAUDE_MODEL_GENERAL", "claude-sonnet-4-5-20250929")
    temp = _ler_float_env("CLAUDE_TEMPERATURE_GENERAL", 0.7)

    msg_sistema = (
        "voce eh um assistente util e direto. responda em pt-br. "
        "se nao souber, diga que nao sabe."
    )

    try:
        r = _cliente().messages.create(
            model=modelo,
            max_tokens=600,
            temperature=temp,
            system=msg_sistema,
            messages=[{"role": "user", "content": pergunta}],
        )
        return _pegar_texto(r)
    except RateLimitError:
        return "ACABOU O DINHEIRO (sem cota. olha a api do claude)."
    except AuthenticationError:
        return "parece que a api key do claude ta errada. confere ANTHROPIC_API_KEY no .env."
    except APIConnectionError:
        return "nao consigo conectar na rede. tenta dnv mais tarde."


def converter_para_expressao(pergunta: str) -> str:
    # temperature 0 pq quero consistencia total
    modelo = os.getenv("CLAUDE_MODEL_MATH", os.getenv("CLAUDE_MODEL_GENERAL", "claude-sonnet-4-5-20250929"))

    msg_sistema = (
        "converta a pergunta em UMA expressao matematica valida. "
        "responda somente com a expressao, sem explicacao, sem texto extra, sem markdown. "
        "permitido: numeros, + - * / % parenteses e unario +/-."
    )

    try:
        r = _cliente().messages.create(
            model=modelo,
            max_tokens=64,
            temperature=0,
            system=msg_sistema,
            messages=[{"role": "user", "content": pergunta}],
        )
    except Exception as e:
        # se der ruim, deixar o router cair no fallback final (llm geral)
        raise RuntimeError("falha ao converter pra expressao") from e

    bruto = _pegar_texto(r)

    # limpar acidentes comuns sem ficar engessado
    bruto = bruto.strip("`").strip()
    bruto = bruto.splitlines()[0].strip()
    bruto = re.sub(r"^expressao\s*:\s*", "", bruto, flags=re.IGNORECASE).strip()

    return bruto


def _pegar_texto(resposta) -> str:
    # anthropic devolve lista de blocos (text, etc). aqui so junta textos.
    partes = []
    for bloco in getattr(resposta, "content", []) or []:
        if getattr(bloco, "type", None) == "text":
            partes.append(getattr(bloco, "text", "") or "")
    return ("".join(partes)).strip()


def _ler_float_env(chave: str, padrao: float) -> float:
    v = os.getenv(chave)
    if not v:
        return padrao
    try:
        return float(v)
    except ValueError:
        return padrao


# coisa q daria pra fazer mas n fiz pq ia virar overengineering:
# - retry/backoff
# - logs de tokens/custo
# - validar a expressao do claude com regex antes de mandar pra calculadora (ja tem whitelist la)
