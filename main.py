import os

ENTRY = (
    "ChairPile ($PILE) securitizes the bedroom chair holding nine outfits "
    "that are neither clean nor dirty, unlocking only when laundry day "
    "finally claims them."
)


class GateError(RuntimeError):
    pass


def check_gate(text):
    if not text.strip():
        raise GateError("gate_empty: entry text is blank")
    if not 1 <= len(text) <= 160:
        raise GateError(f"gate_length: {len(text)} chars, need 1..160")
    if "\n" in text.strip() or "\r" in text:
        raise GateError("gate_one_line: entry must be a single line")
    if sum(text.count(mark) for mark in ".!?") != 1 or not text.endswith("."):
        raise GateError("gate_one_sentence: entry must be one sentence")
    if not text.startswith("ChairPile ($PILE) "):
        raise GateError("gate_name: entry must open with the coin name and ticker")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError("gate_utf8: entry text is not valid UTF-8") from exc


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise GateError("gate_write: entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
