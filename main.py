#!/usr/bin/env python3
"""Write the one-line entry to entry.txt and verify it byte for byte."""

import os

ENTRY = "I deployed on Friday at 4:59pm, so my weekend is now just refreshing error logs in different outfits."


def validate(entry):
    data = (entry + "\n").encode("ascii")  # raises if not plain ASCII
    if not 1 <= len(data) <= 140:
        raise ValueError(f"entry is {len(data)} chars incl. newline; must be 1-140")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return data


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        os.makedirs(env, exist_ok=True)
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    data = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise IOError("read-back of entry.txt is not byte-identical")
    print(ENTRY)


if __name__ == "__main__":
    main()
