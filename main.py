"""Your Game Character's One-Line Yelp Review of How You Play.

Judge criteria, in order:
  C1 Yelp review by game character rating player
  C2 joke about one concrete habit
  C3 character voice/pettiness
  C4 star format does joking
  C5 every word earns place

Six candidates from different mechanism families, scored 0-3 per
criterion. Winner: highest total, then C2,C3,C4,C5,C1, then name.
Writes one UTF-8 line, 1-199 chars, to /output/entry.txt.
"""

import os

CANDIDATES = [
    ('respawn-pit-rent',
     "★☆☆☆☆ He has died to the same spike pit 47 times and calls it 'learning the timing'; I respawn, he repeats, and the pit has started charging rent.",
     (3, 3, 3, 3, 3)),
    ('save-scum-nine-lives',
     "★☆☆☆☆ Reloads every bad roll and rage-quits every fair loss; somehow I'm the one with nine lives and he's the one who can't take one death.",
     (3, 3, 3, 3, 2)),
    ('potion-hoard-rat',
     "★★☆☆☆ Carries 99 healing potions 'for the final boss,' then dies to a rat with a full inventory; five stars for storage, one for survival.",
     (3, 3, 2, 3, 3)),
    ('afk-wall',
     '★☆☆☆☆ Left me facing a wall for three hours while he made tea; the wall now knows my backstory better than he does.',
     (3, 2, 3, 2, 3)),
    ('cutscene-king',
     "★★☆☆☆ Skipped every cutscene, then asked why we're avenging a king he's never met; great reflexes, zero plot retention.",
     (3, 2, 2, 2, 3)),
    ('cheese-romance',
     '★★★☆☆ Ignores the main quest to romance a shopkeeper and steal her cheese; terrible hero, excellent small-business saboteur.',
     (3, 2, 3, 2, 2)),
]


def validate(candidates):
    assert len(candidates) >= 5
    assert len({n for n,_,_ in candidates}) == len(candidates)
    assert len({t for _,t,_ in candidates}) == len(candidates)
    for name, text, scores in candidates:
        assert 1 <= len(text) <= 199, (name, len(text))
        assert "\n" not in text and text == text.strip()
        assert "★" in text, name  # star-rating energy (C1/C4)
        assert len(scores) == 5 and all(0 <= s <= 3 for s in scores)
    return True


def rank_key(candidate):
    name, text, (c1,c2,c3,c4,c5) = candidate
    return (sum((c1,c2,c3,c4,c5)), c2, c3, c4, c5, c1)


def select_winner(candidates):
    validate(candidates)
    best = max(rank_key(x) for x in candidates)
    return sorted([x for x in candidates if rank_key(x)==best])[0]


def main():
    winner = select_winner(CANDIDATES)
    assert select_winner(list(reversed(CANDIDATES))) == winner
    totals = sorted((sum(x[2]) for x in CANDIDATES), reverse=True)
    assert totals[0] - totals[1] >= 1  # sheet margin over runner-up
    assert sum(1 for x in CANDIDATES if sum(x[2]) == totals[0]) == 1
    assert len(winner[1].encode("utf-8")) <= 220  # byte sanity, scorer counts chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as fh:
        fh.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    main()
