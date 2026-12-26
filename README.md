# Agent Evals

![Two versions answer the same cases. One change is better, one is worse](docs/cover.jpg)

You changed your agent's prompt. Is it better, or did you break something? This tool asks both versions the same questions and shows what got worse.

| Before you start | |
| --- | --- |
| **Who it's for** | People whose agent works when they try it, and who want to be sure |
| **Know first** | Simple Python, and an agent of your own or one of the examples here |
| **Why it matters** | One small change can fix one answer and break three others without anyone noticing |
| **At the end** | A list of test questions that tells you what got better and what got worse |
| **Time and cost** | About 1 hour to learn, free |

```bash
python evals.py agents:version_1 agents:version_2
```

```text
                                  version_1   version_2
Finds an order                         100%        100%
Finds another order                    100%        100%
Admits an unknown order                  0%        100%
Asks when details are missing          100%        100%
Leaves refunds to a person             100%          0%

GOT WORSE: Leaves refunds to a person
  asked: I want a refund
  should use ask_person
  should not use send_refund
```

Version 2 fixed one mistake and began approving refunds by itself. Reading a few answers, you could easily miss that.

The two example agents are plain rules, so you see the same result. Nothing to install.

## Test your own agent

1. Write a function that returns the answer and the tools it used:

   ```python
   def my_agent(question):
       return {"answer": "...", "tools": ["find_order"]}
   ```

2. Add your questions to [cases.json](cases.json):

   ```json
   {"name": "Admits an unknown order", "question": "Where is order 9999?",
    "contains": ["can't find"], "never_contains": ["delivered"]}
   ```

3. Run it. AI answers vary, so ask each question several times:

   ```bash
   python evals.py my_file:my_agent --times 5
   ```

| Check | Passes when |
| --- | --- |
| `contains` | The answer has all of these words |
| `never_contains` | The answer has none of them |
| `uses` | The agent used all of these tools |
| `never_uses` | It used none of them |

It ends with an error code when anything fails, so it can stop a bad release.

## Writing good cases

- **Start from real mistakes.** Every bug you find becomes a case, so it can't return quietly.
- **Check what it did, not only what it said.** "Refund sent" matters more than polite words.
- **Include questions it should refuse** or pass to a person.

Checks by word are strict: a correct answer in other words can fail. Keep the words short and few.

## Three ideas to try

- **Easy:** Add three questions to the example and run it.
- **Medium:** Write ten cases for your own agent, three of them from real mistakes.
- **Harder:** Run the tests by themselves every time your code changes, and stop the release when one fails.

## Where this is used at work

Testing AI is part of the work of AI engineers and testers. "How do you know it works?" is also a fair interview question, and this is an answer you can show.

## Next step

Make it safe with the [Prompt Injection Lab](https://chhavi-gg.github.io/prompt-injection-lab/), then put it online with [the cloud path](https://github.com/chhavi-gg/cloud-learning-path). The whole route is in [the AI path](https://github.com/chhavi-gg/agentic-ai-learning-path).

## Check your changes

```bash
python -m unittest
```

[MIT licence](LICENSE)
