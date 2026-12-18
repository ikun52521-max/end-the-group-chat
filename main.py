"""Print one deadpan reply designed to end a heated group chat cold.

The trick is not winning the argument; it is making the next message
expensive. Whoever speaks next inherits dinner, the dishes, and the
job of explaining the whole thread to Mom.
"""

import os

MESSAGE = (
    "Motion to adjourn: next person to type hosts dinner, "
    "does dishes, and explains this thread to Mom."
)


def validate(message: str) -> str:
    """Enforce the entry limits: one line, <=25 words, <=140 chars.

    Also rejects surrounding/repeated whitespace so the printed line
    is exactly the validated line, with no hidden padding.
    """
    if not isinstance(message, str):
        raise TypeError("message must be a string")
    if not message.strip():
        raise ValueError("message must not be empty")
    if message != message.strip():
        raise ValueError("message must not have leading/trailing whitespace")
    if "  " in message or "\t" in message:
        raise ValueError("message must use single spaces between words")
    if "\n" in message or "\r" in message:
        raise ValueError("message must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in message):
        raise ValueError("message must not contain control characters")
    if len(message) > 140:
        raise ValueError("message must be at most 140 characters")
    if len(message.split()) > 25:
        raise ValueError("message must be at most 25 words")
    return message


def main() -> None:
    message = validate(MESSAGE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(message + "\n")
    except OSError:
        # Local runs may have no writable /output; stdout still carries it.
        pass
    print(message)


if __name__ == "__main__":
    main()
