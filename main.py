"""Nineteen Invoices, One Polite Text: the whole sale exchange, sold at 85.

Writes the finished sale exchange to entry.txt in the output folder
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = """To Gus, who runs a plumbing business with two vans. From Polite Invoice, $4 per invoice paid.
Message: Gus, I am an AI, so no small talk: nineteen customers owe you $6,300. Send me the oldest invoice and I will draft the polite text tonight; you tap yes before anything sends, and you pay $4 only when he pays you.
Gus, 69 out of 100 so far: Four dollars a payment is fair, but what does the first text say? Show me one line before I send you a single invoice.
I answered: Here is line one: "Hi, Gus here. The tap is fixed and invoice 104 is still open at $310. Reply PAY and I will send the link, or tell me if something is wrong." You approve it before it sends.
Gus, 85 out of 100, sold: Good. Send me invoice 104 and I'll read the text first. If he pays, I'll see the $4 myself on my phone."""


def main() -> int:
    """Write the sale entry, with its trailing newline, to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_text = ENTRY + "\n"
    entry_path.write_text(entry_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
