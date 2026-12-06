# Hot Take: one sentence, the most controversial but true take on AI coding agents, for the make.fun competition.
# The take names a specific practice (code review) and claims it is obsolete because nobody reads the code anymore, including the agent.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "AI coding agents have made code review obsolete - not because the code is better, but because nobody reads it anymore, including the agent."
LIMIT = 199


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
