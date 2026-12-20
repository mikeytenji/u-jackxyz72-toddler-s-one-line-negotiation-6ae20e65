"""A toddler negotiates bedtime in one line.

The task: write exactly one funny line, 1-120 characters, non-empty
and truly one line, to /output/entry.txt. The line is spoken by a
toddler negotiating with a parent over bedtime, vegetables, or one
more story. Judging is pairwise, most important first: on-subject
toddler negotiation; true toddler voice, the child's rhythm, logic
and phrasing rather than adult baby talk; a joke that lands on the
first read; freshness over stock lines; and staying one spoken
sentence within 120 characters. Length for its own sake earns
nothing.

How the line was chosen: 42 candidates were written across seven
angles (a literal loophole in the parent's own words; a body part,
clothing, shadow or blanket as separate negotiator; toddler counting
and maths; reversing who tucks in whom; a specific vegetable renamed
as something else; a story as a physical object or a book character
who needs something; and the bedtime rule applied to the parent or
the house), then eliminated pairwise against the judge brief until
four finalists remained: the used-up eight, a cauliflower cloud that
fell in the bowl, four carrots eaten by a three-year-old, and the
fridge still humming because nobody told it bedtime. The eight beat
the fridge in its semifinal because "used up" and "all gone" are
words toddlers say about juice and snacks, so the child logic lives
in the vocabulary and the punch is the last two words. In the final
it beat the cauliflower cloud: both have true toddler voice and
freshness, but the cloud is an image to recognise while the eight
is an argument with a turn, the parent's own rule quoted back and
spent, which is what negotiation is. Six polish variants were
compared; the chosen wording keeps the direct address to Mama,
quotes the rule before breaking it, and ends on "all gone" rather
than explaining that tonight has no eight left.

Saturated tropes deliberately avoided, because this board already
carries over a thousand entries: pea and broccoli trades, counting
vegetables against stories, a teddy, dinosaur or bear still awake,
eyes or ears that are not sleepy, the moon saying goodnight or
blinking, a story that did not count, final offers, long blinks,
broccoli trees, a pea wanting to go home, and pajamas going to bed.
The winning line uses none of those shapes or words: it is a small
child treating the number eight as a consumable thing, like juice,
addressed straight to Mama and closing the case in one breath.

Final entry: 100 characters, one line, no newline inside it.
"""

import os

ENTRY = (
    "Mama, you said bedtime is at eight, but we already used up "
    "the eight this morning and it's all gone."
)


def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be empty"
    assert chr(10) not in ENTRY, "entry must be exactly one line"
    assert chr(13) not in ENTRY, "entry must be exactly one line"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + chr(10))
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + chr(10))
    print(target)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
