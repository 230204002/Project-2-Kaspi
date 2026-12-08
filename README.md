# Kaspi.kz | Delivery tariff changes and seller profitability
Data Analytics — Project 2, Task 2 | Scenario analysis (synthetic data)

## Business question
Which seller order-size groups could lose the largest share of profit per order after the delivery tariff change reported for 1 January 2026? The comparison uses matched seller-months in January–June 2025 and 2026. The bottleneck is the delivery-cost charge in the seller's order settlement, not the whole delivery process.

## Process and possible causes
Order received → Product picked and packed → Delivery service → **Delivery fee charged to seller (cost bottleneck)** → Settlement → Seller profit.
Possible mechanisms: (1) higher delivery charges per order, (2) lower order values spreading a fixed charge over less revenue, (3) category-specific product cost/margin, (4) geographical delivery mix. The first two are tested in this scenario; category and location are descriptive only. These are proposed mechanisms, not verified causes at Kaspi.

## Evidence and verification status
The course brief (29 October 2026, p. 10) reports a 1 January 2026 seller tariff change, more than 150 million orders delivered in 2025, and approximately KZT 85 billion in 2025 delivery subsidies. It cites [Finratings](https://finratings.kz/news/9941-kaspi-dostavka-stanet-dorozhe-kogo-zatronut-novye-tarify-s-2026-goda/). The link was recovered from the supplied brief, not independently opened. The brief was available on 1 December 2026. The figures are reported contextual anchors, not seller-level observations.

Two additional independent public sources must be checked and cited before submission to satisfy the three-source rule. Suggested starting points (not verified evidence): [Kaspi seller guide](https://guide.kaspi.kz/partner/ru/) for the old and new tariff schedules, and [Kaspi investor relations](https://ir.kaspi.kz/) for annual reports and marketplace disclosures. Record specific page URLs, publication/access dates and relevant figures; do not count these homepages alone as evidence. If the source does not support the premise, revise it. No external source was downloaded in this session.

## Data and reproducibility
Install Python 3, NumPy, pandas and SciPy. Run `python generate_data.py` then `python analysis.py`. The first script creates synthetic raw data using seed 322026; the second standardizes categories, removes exact duplicates, restores a city only from consistent records for the same seller, recalculates derived profit and margin, checks validity and writes the clean CSV. It prints and saves statistical results. See data_note.pdf for the dictionary and assumptions. The model intentionally holds order values and non-delivery costs constant to isolate a hypothetical fee increase. This is not a measured historical change or a causal estimate for Kaspi.

## Hypotheses (defined before testing)
- H0a: Mean seller profit per order is equal in Jan–Jun 2025 and Jan–Jun 2026. H1a: It differs. Paired t-test on 120 seller-level means.
- H0b: Mean profit-margin loss is equal for small- and large-order sellers. H1b: It differs. Welch's two-sample t-test on 60 sellers per group. Two-sided tests, alpha = 0.05.

## Findings and next action
The scenario gives a KZT 221.42 mean per-order profit loss and 2.87 percentage points more margin loss for low-value sellers. Both null hypotheses are rejected within the synthetic model. Because the fee rise is built into the simulation, these p-values describe the model only. Obtain anonymized actual seller settlement records, validate the tariff schedules and repeat the tests before adopting changes. Pilot consolidated orders or tiered shipping subsidies; compare net profit and delivery quality with a control group. The next constraint may be fulfilment capacity.

## Confidence intervals and effect sizes
Following the dataset lecture (slide 13), the 95% paired mean-loss confidence interval is KZT 217.05 to 225.78, with paired Cohen dz = 9.17. The Welch margin-loss difference interval is 2.56 to 3.18 percentage points, with pooled-SD Cohen d = 3.34. These quantify uncertainty within the simulation, not uncertainty about real Kaspi outcomes. See test_results.csv.
