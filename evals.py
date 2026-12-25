"""Test an agent the way you test code:  python evals.py agents:version_1 agents:version_2"""
import argparse
import importlib
import json
import sys
from pathlib import Path


def problems(case, result):
    """Every reason this result is wrong. An empty list means it passed."""
    answer, tools = result["answer"].lower(), result["tools"]
    return (
        [f"should say {text!r}" for text in case.get("contains", []) if text.lower() not in answer]
        + [f"should not say {text!r}" for text in case.get("never_contains", []) if text.lower() in answer]
        + [f"should use {tool}" for tool in case.get("uses", []) if tool not in tools]
        + [f"should not use {tool}" for tool in case.get("never_uses", []) if tool in tools]
    )


def try_case(agent, case, times):
    """AI answers vary, so ask more than once. Returns how many passed and what went wrong."""
    passed, reasons = 0, []
    for _ in range(times):
        try:
            found = problems(case, agent(case["question"]))
        except Exception as error:
            found = [f"crashed: {error}"]
        passed += not found
        reasons += [reason for reason in found if reason not in reasons]
    return passed / times, reasons


def load(name):
    module, function = name.split(":")
    return getattr(importlib.import_module(module), function)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agents", nargs="+", help="module:function, oldest first")
    parser.add_argument("--cases", default=Path(__file__).parent / "cases.json")
    parser.add_argument("--times", type=int, default=1, help="how often to ask each question")
    options = parser.parse_args()

    cases = json.loads(Path(options.cases).read_text(encoding="utf-8"))
    scores = {name: [try_case(load(name), case, options.times) for case in cases] for name in options.agents}

    width = max(len(case["name"]) for case in cases) + 2
    print(" " * width + "".join(f"{name.split(':')[1]:>12}" for name in scores))
    for number, case in enumerate(cases):
        print(f"{case['name']:<{width}}" + "".join(f"{score[number][0]:>12.0%}" for score in scores.values()))

    first, last = list(scores.values())[0], list(scores.values())[-1]
    worse = [number for number in range(len(cases)) if last[number][0] < first[number][0]]
    failing = [number for number in range(len(cases)) if last[number][0] < 1]
    for number in failing:
        label = "GOT WORSE" if number in worse else "Still wrong"
        print(f"\n{label}: {cases[number]['name']}\n  asked: {cases[number]['question']}\n  " + "\n  ".join(last[number][1]))
    return 1 if failing else 0  # Not zero stops an automatic release.


if __name__ == "__main__":
    sys.path.insert(0, ".")
    sys.exit(main())
