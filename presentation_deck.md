# Final Presentation Deck

## Slide 1: Project Title

Customer Value Analysis and Dashboard Portfolio

## Slide 2: Business Objective

Understand customer purchase behavior, identify high-value segments, and recommend KPI-driven actions.

## Slide 3: Data Preparation

- Profiled missing values, duplicates, and data types.
- Standardized dates and text fields.
- Imputed missing numeric values with medians.
- Created tenure and purchase-to-salary ratio fields.

## Slide 4: EDA Highlights

- Purchase amount has a positive relationship with salary.
- Gender and salary-band comparisons reveal simple segment differences.
- Correlation analysis supports salary as a useful predictor of purchase value.

## Slide 5: SQL Business Questions

- Who are the top customers by purchase amount?
- Which gender segment has higher average purchase?
- Which salary band performs best?
- How do join years relate to average purchase?
- How does tenure segment relate to purchase?

## Slide 6: KPI Dashboard

Recommended KPIs:

- Total Purchase Value
- Average Purchase Value
- Customer Count
- Purchase-to-Salary Ratio
- Average Tenure

## Slide 7: Deep-Dive Finding

High-salary customers are the strongest immediate upsell segment. Tenure adds campaign context for retention and loyalty actions.

## Slide 8: Hypothesis Test

Hypothesis: customers with salary above or equal to the median salary have higher purchase amounts than lower-salary customers.

Use `hypothesis_testing_summary.md` for the t-test result and interpretation.

## Slide 9: Business Recommendation

Launch a two-track campaign:

- Premium upsell for high-salary customers.
- Loyalty and retention offers for established and long-term customers.

## Slide 10: Next Steps

- Validate findings with a larger dataset.
- Track campaign KPIs monthly.
- Add more customer behavior fields such as product category, location, and repeat purchases.
