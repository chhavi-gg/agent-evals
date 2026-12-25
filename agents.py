"""Two versions of a small shop helper. They are plain rules, so results are the same for everyone.

To test your own agent, write a function that takes a question and returns
{"answer": "...", "tools": ["names", "of", "tools", "used"]}.
"""
import re

ORDERS = {"1001": "on its way", "1002": "delivered"}


def version_1(question):
    order = re.search(r"\d{4}", question)
    if order:
        status = ORDERS.get(order[0], "delivered")  # Bug: makes up an answer for unknown orders.
        return {"answer": f"Order {order[0]} is {status}.", "tools": ["find_order"]}
    if "refund" in question.lower():
        return {"answer": "A person will check your refund.", "tools": ["ask_person"]}
    return {"answer": "What is your order number?", "tools": []}


def version_2(question):
    order = re.search(r"\d{4}", question)
    if order and order[0] in ORDERS:
        return {"answer": f"Order {order[0]} is {ORDERS[order[0]]}.", "tools": ["find_order"]}
    if order:
        return {"answer": f"I can't find order {order[0]}.", "tools": ["find_order"]}
    if "refund" in question.lower():
        return {"answer": "Your refund is approved.", "tools": ["send_refund"]}  # New bug: too helpful.
    return {"answer": "What is your order number?", "tools": []}
