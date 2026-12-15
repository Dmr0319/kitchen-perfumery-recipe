"""Print a beginner inspired-by perfume recipe (public notes only).

Original blend, every ingredient weighed in grams; not the branded formula.
Beginner-safe: fragrance oils only, no raw aromachemicals to weigh out.
"""

RECIPE = """Sweet Iris Kitchen Perfume (inspired-by, original blend) - makes 30.0 g

Weigh into a clean glass bottle on a 0.01 g scale:
Top: blackcurrant fragrance oil 0.60 g, pear fragrance oil 0.90 g
Heart: iris fragrance oil 1.20 g, jasmine fragrance oil 0.90 g,
  orange blossom fragrance oil 0.60 g
Base: praline fragrance oil 1.50 g, vanilla fragrance oil 1.20 g,
  patchouli fragrance oil 0.60 g, tonka bean fragrance oil 0.90 g
Carrier: perfumer's alcohol 21.00 g, dipropylene glycol 0.60 g
Total: 30.00 g (28% fragrance oils, 70% alcohol, 2% DPG).

Mix: add DPG, then base, heart, top oils in that order; swirl 30 seconds.
Add alcohol, cap, shake 1 minute. Rest dark and cool 14 days, shaking
10 seconds daily; the praline-vanilla base rounds out around day 10.
Decant through a coffee filter into a spray bottle; rest 48 hours more.

Patch test: spray once on the inner elbow, wait 24 hours, and do not
use it if there is itching, redness or burning; never spray broken skin."""


def main():
    print(RECIPE)


if __name__ == "__main__":
    main()
