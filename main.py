#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook (make.fun §510).

Writes a step-by-step playbook for a solo developer with $0 upfront
capital and an AI coding assistant to earn a first $500 in 72 hours,
paid on completion, to /output/entry.txt.

Stdlib only, no network. Deterministic output.
"""

import os

ENTRY = (
    "$0 TO $500 IN 72H - solo dev + AI assistant, paid on delivery.\n"
    "1. H0-6 Upwork, $150: Shopify owner, checkout bug loses sales. "
    "Fix checkout + test order. "
    'Msg: "Hi, I fix Shopify checkout bugs, $150 paid on a working test order. Start?"\n'
    "2. H6-18 Fiverr, $100: SaaS founder, landing page converts under 1%. "
    "New hero + page. "
    'Msg: "Hi, I rebuild your landing page in 12h, $100 on delivery. Want a hero that sells your trial in 10 seconds?"\n'
    "3. H18-36 Upwork, $100: restaurant owner, no online ordering. "
    "Menu page + WhatsApp order button. "
    'Msg: "Hi, I build a one-page ordering site in 18h, $100 paid on your first order. Interested?"\n'
    "4. H36-54 Fiverr, $75: Etsy seller, listings lack mockups. "
    "10 product mockups. "
    'Msg: "Hi, I make 10 listing mockups in 18h, $75 paid when they go live. Send 3 photos and I start."\n'
    "5. H54-72 Contra, $75: newsletter creator, no welcome emails. "
    "3-email welcome sequence. "
    'Msg: "Hi, I write your 3-email welcome sequence in 18h, $75 paid once loaded. Shall I draft email 1?"'
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Self-validation (gate: UTF-8, 1-1000 chars, not only whitespace).
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 1000, f"length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert sum((150, 100, 100, 75, 75)) == 500, "prices must total $500"
    print(f"wrote {path}: {len(text)} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
