"""Day 7 practice - prompts as an interface: build, parse, repair.

Pure Python, no API key needed. We simulate model replies as plain
strings and practice the part that is yours as an engineer: assembling
the messages, validating the structured output instead of trusting it,
and building a repair prompt when validation fails.

Complete the 3 TODOs yourself, then run this file. Success = the valid
reply parses, the reply with a disallowed sentiment is rejected with an
error naming the field, and the repair prompt quotes that error back.
"""

import json

ALLOWED_SENTIMENTS = {"positive", "negative", "neutral"}


def build_messages(system, examples, user_input):
    """Assemble chat messages in order.

    examples is a list of (user_text, assistant_text) few-shot pairs.
    Return [{"role": "system", ...}, then user/assistant per example,
    then the final user message].
    """
    # TODO 1: system first, examples in order, user_input last
    raise NotImplementedError


def parse_sentiment_response(text):
    """Parse and validate a model reply that should be JSON.

    Required: "sentiment" in ALLOWED_SENTIMENTS and "confidence" a
    number between 0 and 1. Return the dict; raise ValueError with a
    clear message naming the problem field on any violation
    (including text that is not JSON at all).
    """
    # TODO 2: json.loads, then check fields, types and ranges
    raise NotImplementedError


def repair_prompt(bad_text, error):
    """Build the follow-up message asking the model to fix its reply.

    It must quote the bad reply and the validation error, and ask for
    corrected JSON only - no explanation.
    """
    # TODO 3: one clear repair instruction containing bad_text + error
    raise NotImplementedError


if __name__ == "__main__":
    messages = build_messages(
        "Classify the sentiment. Reply with JSON only.",
        [("I love this course", '{"sentiment": "positive", "confidence": 0.95}')],
        "The lecture was okay, nothing special",
    )
    print("messages:", [m["role"] for m in messages])
    # Expected: ['system', 'user', 'assistant', 'user']

    good = '{"sentiment": "neutral", "confidence": 0.7}'
    print("parsed:", parse_sentiment_response(good))

    bad = '{"sentiment": "mixed", "confidence": 0.6}'
    try:
        parse_sentiment_response(bad)
        print("ERROR: bad reply was accepted")
    except ValueError as e:
        print("rejected as expected:", e)
        print("repair prompt:\n", repair_prompt(bad, str(e)))
