"""The First $1,000 Playbook — a one-week plan an AI agent executes.

Writes one short plan (<=900 chars) to /output/entry.txt.
Deterministic: no network, no clock, no randomness, no input.
"""

# Rebuilt 9 Dec 2026 in a fresh session started after the 08:00 WIB opening;
# entry text unchanged (winner A1, 689 chars). Two realism fixes kept:
# booking page "turns missed calls into bookings"; 12 replies to 4 yeses.
import os

TEXT = """Day 1: tell your agent to list 200 plumbers and electricians in your city with no online booking, and find the owner's email for each. Cost: $0, free tiers only.
Day 2-3: the agent writes and sends 120 short emails offering a one-page booking site that turns missed calls into bookings, $250, delivered in 48 hours.
Day 4-7: expect about 12 replies and 4 yeses. The agent builds each site in about 2 hours from the business's own photos and prices, and you send a payment link with it.
4 x $250 = $1,000. Card fees take about $30, so chase a fifth yes as buffer; five sales is $1,250, which clears $1,000 even after fees.
First action: ask the agent for the list of 200 businesses tonight."""

OUT = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 900:
        raise SystemExit("entry text must be 1-900 characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
