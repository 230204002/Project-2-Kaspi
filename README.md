# Kaspi.kz | Delivery tariff changes and seller profitability
Data Analytics — Project 2, Task 2 | Scenario analysis (synthetic data), v2.0

## Business question
Which order-value group could lose more profit margin if the 2026 delivery tariff is higher than the 2025 tariff? Compare matched seller-months in January–June 2025 and 2026. The business problem is potential seller margin pressure after the reported tariff revision. The cost bottleneck is the delivery charge deducted in order settlement.

## Process and possible causes
Order received → picking and packing → delivery → **seller delivery fee at settlement (cost bottleneck)** → profit. Possible mechanisms: (1) tariff rate change, (2) low order value relative to the fee, (3) product cost and category mix, (4) delivery type and parcel weight. The model tests the first two; the other mechanisms require additional data. The bottleneck is a proposed cost constraint, not an observed queue.

## Evidence and sources
1. [Kaspi Guide: official seller delivery tariff PDF](https://guide.kaspi.kz/cdn/content/pay/product/documents/Magazin/stoimost-servisa-kaspi-dostavka-s-1-1-2026.pdf?ri=9a0d33bb-4509-44d3-ae45-e8c37c719e28). Effective 1 January 2026; PDF supplied and inspected 8 December 2026. Tariffs in KZT excluding VAT. For example: 199.14 for orders KZT 3,000–4,999; 699.14 (City) or 799.14 (National/Express) for KZT 5,000–9,999; for orders at least KZT 10,000 and parcels under 5 kg, 1,099.14 / 1,299.14 / 1,699.14 for City / National / Express respectively. These rates are used directly in the generator.
2. [Sergey Nikitin, Digital Business: Kaspi Магазин меняет тарифы доставки для продавцов](https://digitalbusiness.kz/2025-12-15/kaspi-magazin-menyaet-tarifi-dostavki-dlya-prodavtsov/), 15 December 2025. Article screenshots supplied and inspected 8 December 2026. Reports a seller tariff change from 1 January 2026 while buyer prices remain unchanged, citing taxes, rent and logistics costs. Reports over 150 million delivered orders in 2025 and subsidies of about KZT 85bn in 2025, with about KZT 100bn planned for 2026. These are context, not inputs for the seller profit model.
3. [Finratings: Kaspi delivery will become more expensive](https://finratings.kz/news/9941-kaspi-dostavka-stanet-dorozhe-kogo-zatronut-novye-tarify-s-2026-goda/). Cited in the course brief (29 October 2026, p. 10); link recovered from the brief. The brief reports the tariff change, order volume and subsidy amounts. The original article was not independently opened; publication/access date not verified. Both media reports may rely on the same company announcement.

## Data and reproducibility
One row is one synthetic seller-month. 120 sellers × 6 months × 2 years = 1,440 clean rows, 14 columns; 1,444 raw rows. Scope: ordinary parcels below 5 kg, four cities, four product categories and three delivery types. Each month represents repeated orders at a representative order value, not individual observed transactions. All amounts exclude VAT. No actual seller records or historical 2025 fee schedule are available. For each matched month, the 2025 fee is simulated as 70–90% of the applicable official 2026 fee; this assumption implies a fee increase by construction. Order value, volume and non-delivery cost are held constant across paired months. All sellers, values, margins and delivery mixes are simulated (seed 322026). The official 2026 rates alone are real inputs. Equal groups and limited scope are not representative of Kaspi. No personal data. See data_note.pdf for dictionary. Synthetic data and original code may be reused for coursework; external source rights remain with publishers.

Run `pip install numpy pandas scipy` then `python generate_data.py` and `python analysis.py` in this directory. The first script recreates the raw file; the second removes exact duplicates, normalizes spelling, restores a missing city from the same seller, recalculates profit and margin, validates and checks IQR outliers. `analysis.ipynb` also performs the analysis. Keep original raw data unchanged during cleaning.

## Hypotheses
- H0a: mean profit per order is equal in both periods; H1a: it differs. Paired t-test on 120 seller-level means.
- H0b: mean margin loss is equal for small- and large-order sellers; H1b: it differs. Welch two-sample t-test on 60 sellers per group. Both tests are two-sided, alpha 0.05. Seller-level aggregation avoids treating repeated months as independent. The simulated sellers are independent; n=60 or 120 supports approximate mean inference. Welch does not require equal variances.

## Results
- Mean profit falls from KZT 2,789.06 to 2,608.87: loss KZT 180.18 per order (paired t=24.61, p=1.69e-48; 95% CI 165.68–194.68; paired Cohen dz=2.25). H0a rejected in the model.
- Mean margin loss: small 2.0204 pp vs large 1.2390 pp; difference 0.7814 pp (Welch t=7.38, p=7.71e-11; 95% CI 0.5709–0.9918 pp; pooled Cohen d=1.35). H0b rejected in the model.

## Advice and limitations
Prioritize checking low-order-value sellers for margin pressure; pilot bundled orders or targeted delivery support, and compare contribution profit and delivery quality with a control group. Obtain actual 2025 rates and anonymized settlement data before any business decision. These results are conditional on the assumed 2025 discount and fixed other inputs, not empirical evidence of actual seller losses. No actual company effect or causality can be inferred from the p-values. The model excludes VAT, returns, heavier products and changing demand. A new bottleneck could emerge in fulfilment if order bundling succeeds.
