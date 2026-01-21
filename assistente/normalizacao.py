from __future__ import annotations

import re
from typing import Optional


_RE_PALAVRAS_MAT = re.compile(
    r"\b(quanto|calcula|calcular|resultado|soma|somar|subtrai|subtrair|divide|dividir|multiplica|multiplicar|vezes|por cento|%)\b",
    flags=re.IGNORECASE,
)

_RE_TEM_NUM = re.compile(r"\d")
_RE_TEM_OP = re.compile(r"[\+\-\*\/%]")


def parece_matematica(pergunta: str) -> bool:
    p = (pergunta or "").strip()
    if not p:
        return False

    # heuristica simples: tem numero e (op ou palavras tipicas)
    tem_num = bool(_RE_TEM_NUM.search(p))
    tem_op = bool(_RE_TEM_OP.search(p))
    tem_palavra = bool(_RE_PALAVRAS_MAT.search(p))

    # "15% de 200" nao tem op explicito, mas eh conta
    if tem_num and ("%" in p or "por cento" in p.lower()):
        return True

    return tem_num and (tem_op or tem_palavra)


def normalizar_pergunta_matematica(pergunta: str) -> str:
    s = (pergunta or "").lower().strip()

    # remove pontuacao q so atrapalha (mantem virgula pq eh decimal em pt-br)
    s = re.sub(r"[^\w\s\+\-\*\/%\(\),\.]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()

    # troca virgula decimal por ponto (bem naive, mas serve pro mvp)
    # ex: "2,5 + 1" -> "2.5 + 1"
    s = _virgula_decimal_para_ponto(s)

    # palavras -> operadores
    s = s.replace(" vezes ", " * ")
    s = s.replace(" x ", " * ")
    s = s.replace(" multiplicado por ", " * ")
    s = s.replace(" dividido por ", " / ")
    s = s.replace(" mais ", " + ")
    s = s.replace(" menos ", " - ")

    # caso especial: "x% de y" -> (x/100)*y
    s = _transformar_percentual_de(s)

    # tira "quanto e", "qual e" etc pra sobrar so a conta
    s = re.sub(r"\b(quanto|qual|e|eh|é|da|de|do|a|o)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()

    return s


def extrair_expressao_simples(texto: str) -> Optional[str]:
    # tenta pegar so o que parece expressao (pra nao mandar lixo pro ast)
    t = (texto or "").strip()
    if not t:
        return None

    # pega a primeira "sequencia" de tokens matematicos
    m = re.search(r"[0-9\.\+\-\*\/%\(\)\s]{3,}", t)
    if not m:
        return None

    expr = m.group(0).strip()
    return expr or None


def _transformar_percentual_de(s: str) -> str:
    # cobre: "15% de 200" e tb "15 por cento de 200"
    s = s.replace("por cento", "%")

    def repl(m: re.Match) -> str:
        x = m.group("x")
        y = m.group("y")
        return f"(({x})/100)*({y})"

    # x% de y
    s = re.sub(
        r"(?P<x>\d+(?:\.\d+)?)\s*%\s*de\s*(?P<y>\d+(?:\.\d+)?)",
        repl,
        s,
    )
    return s


def _virgula_decimal_para_ponto(s: str) -> str:
    # troca 12,34 por 12.34 (nao mexe em "1, 2" pq ai eh lista/ruido)
    return re.sub(r"(\d),(\d)", r"\1.\2", s)


# ideia q dava pra fazer e n fiz:
# - lidar com "milhao", "mil", "duzia" etc (viraria outro projeto rapidinho)
