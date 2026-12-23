# AI Debate Arena

A multi-agent system with three agents: PRO, CON and a Judge.
The judge decides whether another round is needed and what it should focus on.

    motion -> PRO <-> CON -> Judge -> verdict
               ^               |
               +-- follow-up --+

## Run
1. Get an API key from https://console.groq.com
2. `pip install -r requirements.txt`
3. `export GROQ_API_KEY=your_key` (PowerShell: `$env:GROQ_API_KEY="your_key"`)
4. `streamlit run app.py` or `python debate.py "Your motion"`
5. `python evaluate.py` to compare against a single prompt

Set the `MODEL` environment variable to use another model.

## Results
Add your evaluate.py output here.

## Limitations
- Agents share one model, so they can share the same mistakes.
- The judge has no fact-checking tool and may reward persuasive but wrong arguments.
- Free-tier rate limits make runs slow or make them fail.
