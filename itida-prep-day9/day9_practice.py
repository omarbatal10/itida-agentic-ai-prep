"""Day 9 practice - the control layer around an LLM call.

Pure Python, no API key and no model download needed. Whether the
model runs behind an external API or locally (Ollama / Hugging Face),
your code owns three things: building a valid request payload,
estimating what a call costs, and deciding how long to wait before
retrying a temporary failure.

Complete the 3 TODOs yourself, then run this file. Success = the
valid payload builds, out-of-range temperature and zero max_tokens
are rejected, the sample cost is 0.008 USD, and retry delays go
1, 2, 4 then stay capped.
"""


def build_payload(model, messages, temperature, max_tokens):
    """Build a chat-completion request payload, validating inputs.

    Raise ValueError naming the problem if: model is an empty/non-str
    name, messages is not a non-empty list, temperature is not a
    number in [0, 2] (bool does not count as a number), or max_tokens
    is not a positive int (bool does not count).
    Return {"model": model, "messages": messages,
    "temperature": temperature, "max_tokens": max_tokens}.
    """
    # TODO 1: validate each field, then return the payload dict
    raise NotImplementedError


def estimate_cost_usd(prompt_tokens, completion_tokens,
                      price_per_1k_prompt, price_per_1k_completion):
    """Estimate call cost in USD from token counts and per-1k prices.

    Raise ValueError if any input is negative. Return
    prompt_tokens/1000 * price_per_1k_prompt
    + completion_tokens/1000 * price_per_1k_completion.
    """
    # TODO 2: reject negatives, then compute the estimate
    raise NotImplementedError


def next_retry_delay(attempt, base_seconds, cap_seconds):
    """Exponential backoff delay for a retry.

    attempt is 0 for the first retry. Return
    min(base_seconds * 2**attempt, cap_seconds).
    Raise ValueError if attempt is negative or not an int
    (bool does not count), or if base/cap are not positive.
    """
    # TODO 3: validate, then return the capped doubling delay
    raise NotImplementedError


if __name__ == "__main__":
    payload = build_payload(
        "local-model",
        [{"role": "user", "content": "Classify this study note"}],
        temperature=0.2,
        max_tokens=200,
    )
    print("payload:", payload)

    cost = estimate_cost_usd(2000, 500, 0.003, 0.004)
    print("cost usd:", cost)  # Expected: 0.008

    delays = [next_retry_delay(a, 1, 8) for a in range(5)]
    print("retry delays:", delays)  # Expected: [1, 2, 4, 8, 8]

    bad_calls = [
        lambda: build_payload("", [{"role": "user", "content": "hi"}], 0.2, 200),
        lambda: build_payload("m", [], 0.2, 200),
        lambda: build_payload("m", [{"role": "user", "content": "hi"}], 2.5, 200),
        lambda: build_payload("m", [{"role": "user", "content": "hi"}], 0.2, 0),
        lambda: build_payload("m", [{"role": "user", "content": "hi"}], True, 200),
        lambda: estimate_cost_usd(-1, 500, 0.003, 0.004),
        lambda: next_retry_delay(-1, 1, 8),
    ]
    for call in bad_calls:
        try:
            call()
            print("ERROR: bad call was accepted")
        except ValueError as e:
            print("rejected as expected:", e)
