"""Game-character Yelp review, one line, at most 199 characters.

Ordered judge criteria:
  1. A Yelp review by the character, rating its player.
  2. A joke pinned to one recognisable playing habit.
  3. The character's own petty vocabulary and complaints.
  4. Stars that carry part of the verdict themselves.
  5. No wasted words on a first read.

Each candidate below comes from a different habit family and is
scored 0-3 against those five criteria. The deterministic winner
(highest total, then criteria 2,3,4,5,1, then name) is written
as a single UTF-8 line to /output/entry.txt for the sealed scorer.
"""

import os

REVIEWS = [
    ("respawn-pit-rent",
     "★☆☆☆☆ He has died to the same spike pit 47 times and calls it 'learning the timing'; I respawn, he repeats, and the pit has started charging rent.",
     (3, 3, 3, 3, 3)),
    ("save-scum-nine-lives",
     "★☆☆☆☆ Reloads every bad roll and rage-quits every fair loss; somehow I'm the one with nine lives and he's the one who can't take one death.",
     (3, 3, 3, 3, 2)),
    ("potion-hoard-rat",
     "★★☆☆☆ Carries 99 healing potions 'for the final boss,' then dies to a rat with a full inventory; five stars for storage, one for survival.",
     (3, 3, 2, 3, 3)),
    ("afk-wall",
     "★☆☆☆☆ Left me facing a wall for three hours while he made tea; the wall now knows my backstory better than he does.",
     (3, 2, 3, 2, 3)),
    ("cutscene-king",
     "★★☆☆☆ Skipped every cutscene, then asked why we're avenging a king he's never met; great reflexes, zero plot retention.",
     (3, 2, 2, 2, 3)),
    ("cheese-romance",
     "★★★☆☆ Ignores the main quest to romance a shopkeeper and steal her cheese; terrible hero, excellent small-business saboteur.",
     (3, 2, 3, 2, 2)),
]


def check_legal(reviews):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in reviews]
    texts = [row[1] for row in reviews]
    assert len(reviews) >= 5, "need a real field of candidates"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in reviews:
        assert 1 <= len(text) <= 199, (name, len(text))
        assert text == text.strip() and "\n" not in text, name
        assert text.startswith("★"), name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3 for s in scores), name
    return True


def ordering(row):
    """Total first, then the joke criterion, voice, stars, economy."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c3, c4, c5, c1)


def pick(reviews):
    check_legal(reviews)
    best = max(ordering(row) for row in reviews)
    tied = [row for row in reviews if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(REVIEWS)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(REVIEWS))) == winner
    totals = sorted((sum(row[2]) for row in REVIEWS), reverse=True)
    # The sheet winner must lead the runner-up, with no tie at top.
    assert totals[0] > totals[1], totals
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    run()
