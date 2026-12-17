# Libre-Inspired Kitchen Perfume

[![Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![Rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/wantakimax6/libre-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/wantakimax6/libre-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the make.fun bounty [Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e).

`main.py` writes one short DIY perfume recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`). The
recipe is an original inspired-by blend built only from the public notes —
lavender, mandarin, blackcurrant and petitgrain on top; lavender, orange
blossom and jasmine in the heart; musk, vanilla, cedar and ambergris at the
base — with every ingredient weighed in grams for one 30 g bottle at 15%
fragrance (25.50 g perfumer's alcohol, 4.50 g of oils), three kitchen-table
mixing steps, a 14-day maceration, and a closing patch-test safety note. It
is not the proprietary formula and claims no brand affiliation.

The program validates itself before writing: length within the 1–800
character gate, all ten public notes present once at their weighed amounts
in top/heart/base order, the parts summing to exactly 30.00 g at exactly
15% strength, every gram figure on the card matching the formula, and the
maceration and patch-test steps included with safety closing the card.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT
