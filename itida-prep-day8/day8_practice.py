"""Day 8 practice - function calling: validate, dispatch, report back.

Pure Python, no API key needed. We simulate the model's tool-call
requests as plain dicts and practice the part that is yours as an
engineer: checking the request against the tool schema BEFORE running
anything, executing the real function only if it passes, and packaging
the result as a tool message for the model.

Complete the 3 TODOs yourself, then run this file. Success = the valid
call returns 7, and the unknown-tool, missing-argument and wrong-type
calls are all rejected with errors naming the problem - without any
function being executed for them.
"""

import json

# The tool descriptions you would send to the model. The model picks a
# tool and fills arguments based on these - so names, descriptions and
# parameter types are part of your interface design.
TOOLS = {
    "add": {
        "description": "Add two numbers and return the sum.",
        "parameters": {
            "a": {"type": "number", "required": True},
            "b": {"type": "number", "required": True},
        },
    },
    "get_study_block": {
        "description": "Return the study blocks planned for a prep day (1-14).",
        "parameters": {
            "day": {"type": "integer", "required": True},
        },
    },
}

# The real functions, keyed by tool name. Only these ever run.
REGISTRY = {
    "add": lambda a, b: a + b,
    "get_study_block": lambda day: f"Day {day}: concept 5:30, practice 8:00, project 18:30",
}

TYPE_CHECKS = {
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "string": lambda v: isinstance(v, str),
    "boolean": lambda v: isinstance(v, bool),
}


def validate_tool_call(call, tools):
    """Check a simulated model tool-call against the tool schemas.

    call looks like {"name": "add", "arguments": {"a": 3, "b": 4}}.
    Raise ValueError with a clear message naming the problem if the
    tool does not exist, a required argument is missing, or an
    argument's type does not match the schema. Return None if valid.
    """
    # TODO 1: tool exists? required arguments present? types match?
    raise NotImplementedError


def dispatch_tool_call(call, tools, registry):
    """Validate the call, then execute the real function.

    Validation must happen first - an invalid call must never reach
    the registry. Return whatever the function returns.
    """
    # TODO 2: validate, then call registry[name](**arguments)
    raise NotImplementedError


def tool_result_message(call_id, result):
    """Build the tool message you send back to the model.

    Return {"role": "tool", "tool_call_id": call_id,
    "content": <result as a JSON string>}.
    """
    # TODO 3: json.dumps the result into the content field
    raise NotImplementedError


if __name__ == "__main__":
    good = {"name": "add", "arguments": {"a": 3, "b": 4}}
    result = dispatch_tool_call(good, TOOLS, REGISTRY)
    print("result:", result)  # Expected: 7
    print("message:", tool_result_message("call_1", result))

    bad_calls = [
        {"name": "multiply", "arguments": {"a": 3, "b": 4}},   # unknown tool
        {"name": "add", "arguments": {"a": 3}},                # missing "b"
        {"name": "add", "arguments": {"a": "3", "b": 4}},      # wrong type
        {"name": "get_study_block", "arguments": {"day": True}},  # bool is not an integer here
    ]
    for call in bad_calls:
        try:
            dispatch_tool_call(call, TOOLS, REGISTRY)
            print("ERROR: bad call was accepted:", call)
        except ValueError as e:
            print("rejected as expected:", e)
