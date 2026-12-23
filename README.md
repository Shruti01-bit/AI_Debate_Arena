# AI Debate Arena

A multi-agent system where two agents debate a motion and a judge
decides whether another round is needed.

    motion -> PRO <-> CON -> Judge -> verdict
               ^               |
               +-- follow-up --+

## Agents

| Agent | Role                              | Default model       |
|-------|-----------------------------------|---------------------|
| PRO   | Argues for the motion             | openai/gpt-oss-20b  |
| CON   | Argues against the motion         | qwen/qwen3.8-27b   |
| Judge | Scores, asks follow-ups, decides  | openai/gpt-oss-120b |

Override them with the `MODEL`, `CON_MODEL` and `JUDGE_MODEL` environment variables.

## Setup (Windows PowerShell)

1. Get an API key from https://console.groq.com
2. `pip install -r requirements.txt`
3. `$env:GROQ_API_KEY="your_key"`

On macOS or Linux, use `export GROQ_API_KEY="your_key"` for step 3.

## Run

- Web app: `streamlit run app.py`
- Terminal: `python debate.py "Your motion"`
- Evaluation: `python evaluate.py`

## Evaluation

`evaluate.py` compares the debate system with a single prompt
(gpt-oss-20b) on true/false claims.

| System        | Correct | Time    |
|---------------|---------|---------|
| Single prompt | _ / 5   | _ s     |
| Debate        | _ / 5   | _ s     |

## Limitations

- The judge has no fact-checking tool and may reward persuasive but wrong arguments.
- A stronger model on one side can make a debate unfair.
- Five test claims are too few to draw firm conclusions.
- Preview models and free-tier limits can change.
## LIVE APP URL
https://aidebatearena-cqh39gwibs32cxujtqgpct.streamlit.app/

## Connect: Linkedin[www.linkedin.com/in/shruti-srivastva]
