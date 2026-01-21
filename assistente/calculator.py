from __future__ import annotations

import ast
import operator as op
import re
from dataclasses import dataclass


class ErroExpressao(Exception):
    pass


# operadores permitidos
_OPS_BIN = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Mod: op.mod,
}

_OPS_UN = {
    ast.UAdd: op.pos,
    ast.USub: op.neg,
}


@dataclass(frozen=True)
class ConfigSeguranca:
    max_chars: int = 200
    # whitelist bem basica: nums, espaco, sinais e parenteses e ponto
    whitelist_regex: re.Pattern = re.compile(r"^[0-9\.\+\-\*\/%\(\)\s]+$")


_CFG = ConfigSeguranca()


def avaliar_expressao(expr: str) -> float:
    expr = (expr or "").strip()
    _validar_expr(expr)

    try:
        no = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise ErroExpressao("expressao invalida") from e

    try:
        return float(_avaliar_no(no.body))
    except ZeroDivisionError as e:
        raise ErroExpressao("divisao por zero") from e
    except Exception as e:
        raise ErroExpressao("nao consegui avaliar") from e


def _validar_expr(expr: str) -> None:
    if not expr:
        raise ErroExpressao("vazia")

    if len(expr) > _CFG.max_chars:
        raise ErroExpressao("muito longa")

    if not _CFG.whitelist_regex.match(expr):
        raise ErroExpressao("tem caractere estranho")


def _avaliar_no(no: ast.AST) -> float:
    # numeros
    if isinstance(no, ast.Constant):
        if isinstance(no.value, (int, float)):
            return float(no.value)
        raise ErroExpressao("constante nao permitida")

    # suporte pra python mais antigo (sepa nem precisa mas ok)
    if isinstance(no, ast.Num):  # pragma: no cover
        return float(no.n)

    # (a + b), (a * b) etc
    if isinstance(no, ast.BinOp):
        tipo_op = type(no.op)
        if tipo_op not in _OPS_BIN:
            raise ErroExpressao("op nao permitida")
        return _OPS_BIN[tipo_op](_avaliar_no(no.left), _avaliar_no(no.right))

    # +a, -a
    if isinstance(no, ast.UnaryOp):
        tipo_op = type(no.op)
        if tipo_op not in _OPS_UN:
            raise ErroExpressao("unario nao permitido")
        return _OPS_UN[tipo_op](_avaliar_no(no.operand))

    # qualquer outra coisa (call, attr, name...) nao rola
    raise ErroExpressao("estrutura nao permitida")


# quick test
# if __name__ == "__main__":
#     testes = ["1+2*3", "(15/100)*200", "128*46", "10%3", "-(2+3)"]
#     for t in testes:
#         print(t, "=>", avaliar_expressao(t))


# deixei d fora;
# - limite de tempo / steps no ast pra expressoes gigantes (a whitelist + max len ja ajuda)
