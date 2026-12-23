"""Multi-agent debate: two debaters argue, a judge decides when to stop."""
import json, os, sys
from openai import OpenAI

MODEL = os.getenv("MODEL", "openai/gpt-oss-20b")                # PRO
CON_MODEL = os.getenv("CON_MODEL", "qwen/qwen3.8-27b")          # CON
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "openai/gpt-oss-120b")   # Judge

PRO = "You argue FOR the motion. Rebut your opponent's latest point. Max 120 words. Never invent statistics."
CON = "You argue AGAINST the motion. Rebut your opponent's latest point. Max 120 words. Never invent statistics."
JUDGE = """You are an impartial judge. Judge only the arguments given.
Reply with JSON only:
{"continue": bool, "question": "what the debaters must address next, or empty",
 "pro_score": 1-10, "con_score": 1-10, "winner": "pro|con|tie", "reason": "one or two sentences"}
Set continue=true only if an important point is still unresolved."""

_client = None

def llm(system, user, json_mode=False):
    global _client
    if _client is None:
        _client = OpenAI(api_key=os.environ["GROQ_API_KEY"],
                         base_url="https://api.groq.com/openai/v1", max_retries=5)
    extra = {"response_format": {"type": "json_object"}} if json_mode else {}
    if json_mode:
        model = JUDGE_MODEL
    elif system == CON:
        model = CON_MODEL
    else:
        model = MODEL
    r = _client.chat.completions.create(
        model=model, max_tokens=1500,
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": user}], **extra)
    return r.choices[0].message.content.split("</think>")[-1].strip()

def debate(motion, max_rounds=3, call=llm, log=print):
    transcript, focus, verdict = [], "", {}
    for round_no in range(1, max_rounds + 1):
        for name, system in (("PRO", PRO), ("CON", CON)):
            prompt = f"Motion: {motion}\nDebate so far:\n" + "\n".join(transcript)
            if focus:
                prompt += f"\nThe judge asks you to address: {focus}"
            text = call(system, prompt)
            transcript.append(f"{name} (round {round_no}): {text}")
            log(transcript[-1] + "\n")
        verdict = json.loads(call(
            JUDGE, f"Motion: {motion}\n" + "\n".join(transcript), json_mode=True))
        log(f"JUDGE: {verdict}\n")
        if not verdict.get("continue"):
            break
        focus = verdict.get("question", "")
    return {"transcript": transcript, "verdict": verdict, "rounds": round_no}

if __name__ == "__main__":
    debate(" ".join(sys.argv[1:]) or "Schools should ban smartphones")