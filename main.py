"""A kitchen-table perfume in the sweet iris family, weighed in grams.

Built from public note lists only; this is an original home blend,
not a copy of any branded formula, and it uses fragrance oils so a
beginner never has to handle raw aromachemicals.
Scale it by multiplying every line by the same factor.
"""

BATCH = """Sweet Iris, home batch - 30.00 g in the bottle

Set a clean glass bottle on a 0.01 g scale and weigh in:
  blackcurrant fragrance oil ........ 0.60 g
  pear fragrance oil ................ 0.90 g
  iris fragrance oil ................ 1.20 g
  jasmine fragrance oil ............. 0.90 g
  orange blossom fragrance oil ...... 0.60 g
  praline fragrance oil ............. 1.50 g
  vanilla fragrance oil ............. 1.20 g
  patchouli fragrance oil ........... 0.60 g
  tonka bean fragrance oil .......... 0.90 g
  dipropylene glycol ................ 0.60 g
  perfumer's alcohol ................ 21.00 g
That is 28% fragrance oils, 70% alcohol and 2% DPG by weight.

Order matters: DPG first, then the heavy base oils, the florals,
and the fruity top notes last; swirl for half a minute between
additions. Pour in the alcohol, cap tightly and shake hard for
one minute. Park the bottle somewhere dark and cool for 14 days,
giving it a ten-second shake each day; the praline and vanilla
settle into each other around day ten. Strain through a coffee
filter into a spray bottle and let it sit two more days.

Before wearing it, mist the inside of one elbow and wait a full
day. Any itching, redness or burning means wash it off and stop;
keep it away from broken skin and eyes."""


def main():
    print(BATCH)


if __name__ == "__main__":
    main()
