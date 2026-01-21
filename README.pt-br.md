# Leia em português: README.pt-BR.md

# assistente de AI pra artefact brasil => 

explicação do que é o projeto:
mini assistente em python que vai ter que decidir quando usar uma ferramenta (que neste caso é uma calculadora) e quando usar a LLM (claude)

## explicaçoes rápidas:
- eu usei o claude code, com a API da anthropic, simplesmente porque é uma llm que gosto e eu tinha
créditos por conta de projetos anteriores :') eu ia usar a da openAI, IA esta que gosto igualmente, mas tinha acabado meu dinheiro.
- tudo como rodar o código pelo terminal está bem explicado aqui abaixo. não fiz uma view e isso será explicado no final, com o 'o que posso melhorar no futuro'

## como rodar (passo a passo):
1 - abrir o terminal do vs code com um control + ''

2 - cria e ativa a venv (acho mais seguro) no terminal:

a - 

```bash
python -m venv .venv

b - 
pra ativar a venv:

.\.venv\Scripts\Activate.ps1


4 - baixe as dependencias. pra isso, dê, no terminal, um:
pip install -r requirements.txt

5 - crie o arquivo .env e coloque sua chave:
copy .env.example .env

colocarás tua chave aqui:: ANTHROPIC_API_KEY="sua_chave_aqui"

6 - rode o app no terminal:
python app.py



## logica de implementaçao (simplificado):

o router tenta identificar se a pergunta parece matematica. se parecer, ela normaliza em pt-br (por ex: se a pessoa escreve "vezes" ao invés do símbolo x ou . pra simbolizar multiplicação), tenta avaliar localmente com um ast seguro (sem eval) e se falhar ela pede pro claude converter a pergunta p uma expressao. o claude, entao, avalia e retorna pra ela o seguinte: não é matemática? opa, chefe, beleza. deixe comigo então que eu resolvo. eu respondo. por precaucao temos o fallback final, que é: se der ruim em absolutamente TUDO, responde via claude tb (ultimo recurso, p n crashar mesmo)

exemplos de perguntas:
- quanto é 12 vezes 12? 
- 9000 + 303930202
- quem foi o último rei da frança? (essa eu mesma testei)


## com mais tempo o que eu faria?
certamente uma view web (ou mobile, um dia, quem sabe?!) bonita com react + ts com input e output, além de um indicador claro de quando caiu na calculadora e quando caiu na LLM. uma coisa baseada em principios de UI/UX (que gosto), mas que senti que fazer um bem feito demandaria muito mais tempo. pra ser user-friendly, entao, tiraria o terminal-only.

melhorar normalização, remover ruído (isso é de sempre, mas sempre bom melhorar)