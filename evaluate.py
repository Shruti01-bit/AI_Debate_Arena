"""Compare the debate system with a single prompt on true/false claims."""
import time
from debate import debate, llm

# (claim, is_true). Add 20+ harder ones of your own.
CASES = [
    ("Humans use only 10 percent of their brains", False),
    ("Water boils at a lower temperature at high altitude", True),
    ("The Great Wall of China is easily visible from the Moon", False),
    ("Sharks existed before trees", True),
    ("Lightning never strikes the same place twice", False),
]

def single(claim):
    return llm("Answer with one word: true or false.", claim).strip().lower().startswith("true")

def multi(claim):
    winner = debate(f"This claim is true: {claim}", 2, log=lambda *_: None)["verdict"]["winner"]
    return {"pro": True, "con": False}.get(winner)

for name, fn in (("single prompt", single), ("debate", multi)):
    start, correct = time.time(), 0
    for claim, truth in CASES:
        correct += fn(claim) == truth
    print(f"{name}: {correct}/{len(CASES)} correct, {time.time() - start:.1f}s")
