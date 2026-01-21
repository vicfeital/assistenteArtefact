# read in English: README.md

# ai assistant for artefact brazil => 

project explanation:
a mini python assistant that will have to decide when to use a tool (which in this case is a calculator) and when to use the llm (claude)

## quick notes:
- i used claude code, with the anthropic api, simply because it's an llm i like and i had
credits because of previous projects :') i was going to use openai's, an ai that i like just as much, but i had run out of money.
- everything about how to run the code through the terminal is well explained below. i didn't make a view and this will be explained at the end, with the 'what i can improve in the future'

# how to run (step by step):
1 - open the vs code terminal with a control + ''

2 - create and activate the venv (i think it's safer) in the terminal: 

```bash
python -m venv .venv

to activate the venv:

..venv\scripts\activate.ps1

4 - download the dependencies. for that, run, in the terminal:
pip install -r requirements.txt

5 - create the .env file and put your key:
copy .env.example .env

you will put your key here:: anthropic_api_key="your_key_here"

6 - run the app in the terminal:
python app.py

implementation logic (simplified):

the router tries to identify whether the question looks like math. if it does, it normalizes it in pt-br (for example: if the person writes "vezes" instead of the symbol x or . to symbolize multiplication), tries to evaluate locally with a safe ast (without eval) and if it fails it asks claude to convert the question into an expression. claude, then, evaluates and returns to it the following: it's not math? hey boss, alright. leave it with me then and i'll solve it. i answer. as a precaution we have the final fallback, which is: if it goes wrong in absolutely EVERYTHING, answer via claude too (last resort, so it doesn't crash)

example questions:

- how much is 12 times 12?
- 9000 + 303930202
- who was the last king of france? (i tested this one myself)

# with more time what would i do?

certainly a nice web view (or mobile, one day, who knows?!) with react + ts with input and output, besides a clear indicator of when it fell into the calculator and when it fell into the llm. something based on ui/ux principles (which i like), but i felt that doing a well-made one would demand much more time. to be user-friendly, then, i would remove the terminal-only.

improve normalization, remove noise (this goes on ad eternum, of course, but always good to improve)