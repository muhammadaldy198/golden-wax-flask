# SPDX-License-Identifier: MIT
import os

# Golden Wax Sachet: scented wax class. One 50g jar bottle:
# 45g soy wax + 5g fragrance (10%, 100 drops).
RECIPE = (
    "Golden Wax Sachet, a J'adore-inspired scented wax sachet set "
    "for one 50g jar bottle: melt 45g soy wax flakes in a jug over "
    "simmering water, take off the heat, cool 2 minutes and stir "
    "in 5g fragrance oils (10%, 100 drops) base first: musk 10, "
    "vanilla 10, cedar 5, blackberry 5; then heart: jasmine 10, "
    "lily-of-the-valley 5, tuberose 5, freesia 5, rose 10, orchid "
    "5, plum 5, violet 5; then top last: pear 10, melon 5, "
    "magnolia 5, peach 5, mandarin 5, bergamot 5. Pour into 2 "
    "small moulds, set 4 hours, jar them. Rest cool and dark 7 "
    "days; sniff-test day 3, jasmine should bloom first. Tuck one "
    "sachet in a drawer, dab wrists too: pear sparkles, "
    "jasmine-rose blooms, musk-vanilla-cedar trails 6-8 hours on "
    "clothes. Patch test a crumb rubbed on your inner forearm, "
    "wait 24 hours, skip broken skin, wash off if it itches or "
    "reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
