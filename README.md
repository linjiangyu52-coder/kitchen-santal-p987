# Cold Ash, Warm Skin: 50 g Santal, Weighed

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/linjiangyu52-coder/kitchen-santal-p987/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/linjiangyu52-coder/kitchen-santal-p987/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

An entry for the make.fun competition
[Kitchen Perfumery: The Inspired-by Santal 33 Formula](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2):
a concise do-it-yourself fragrance formula inspired by Santal 33, with
top, heart and base notes in grams, a dilution ratio, mixing and
maceration steps, and a patch-test safety note, in at most 1000
characters.

## The angle

Cold ash over warm skin. The cream comes from sandalwood oil plus
Sandalore, dried down by Atlas cedar, cypriol and a trace of birch tar;
cardamom and violet leaf keep the opening green, while orris butter and
ambrette seed warm the heart. Potent materials are named at the
predilution a home perfumer actually buys (violet leaf and birch tar at
1% in DPG), so every gram on the page is a gram on the scale. The
concentrate totals exactly 9.00 g and, with 41.00 g of perfumer's
alcohol, makes a 50.00 g bottle at a wearable 18%.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the recipe, writes nothing
```

The program self-tests before writing: the concentrate totals 9.00 g,
the finished bottle 50.00 g at 18%, no single note exceeds a quarter of
the concentrate, every note is named with its gram amount, and the
entry fits the 1000-character gate with its maceration steps and
patch-test note present.

## License

MIT — see [LICENSE](LICENSE).
