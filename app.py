import sys

from dotenv import load_dotenv

from assistente.router import rotear_pergunta


def main() -> int:
    load_dotenv()

    print("ai-assistant-tool-router (digite 'sair' pra fechar)")
    while True:
        try:
            pergunta = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nbye")
            return 0

        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            print("bye")
            return 0

        resposta = rotear_pergunta(pergunta)
        print(resposta)

    # nunca chega aqui, mas ok
    # return 0


if __name__ == "__main__":
    raise SystemExit(main())
