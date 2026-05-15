from pathlib import Path

import pandas as pd
from scipy import stats


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / "task1" / "cleaned_dataset.csv"
SUMMARY_PATH = Path(__file__).resolve().parent / "hypothesis_testing_summary.md"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    median_salary = df["Salary"].median()
    high_salary = df[df["Salary"] >= median_salary]["Purchase_Amount"]
    lower_salary = df[df["Salary"] < median_salary]["Purchase_Amount"]

    t_stat, p_value = stats.ttest_ind(high_salary, lower_salary, equal_var=False)
    difference = high_salary.mean() - lower_salary.mean()
    ci = stats.t.interval(
        confidence=0.95,
        df=min(len(high_salary), len(lower_salary)) - 1,
        loc=difference,
        scale=stats.sem(high_salary) + stats.sem(lower_salary),
    )

    conclusion = (
        "The difference is statistically significant at the 5% level."
        if p_value < 0.05
        else "The sample does not show a statistically significant difference at the 5% level."
    )

    content = f"""# Hypothesis Testing Summary

## Business Hypothesis

Customers with salary greater than or equal to the median salary have higher purchase amounts than customers below the median salary.

## Test Design

- Test: Welch two-sample t-test
- Group 1: salary >= median salary ({median_salary:,.2f})
- Group 2: salary < median salary ({median_salary:,.2f})
- Null hypothesis: both groups have the same average purchase amount.
- Alternative hypothesis: the groups have different average purchase amounts.

## Results

| Metric | Value |
| --- | ---: |
| High-salary group mean purchase | {high_salary.mean():,.2f} |
| Lower-salary group mean purchase | {lower_salary.mean():,.2f} |
| Difference in means | {difference:,.2f} |
| t-statistic | {t_stat:.4f} |
| p-value | {p_value:.4f} |
| 95% confidence interval, lower | {ci[0]:,.2f} |
| 95% confidence interval, upper | {ci[1]:,.2f} |

## Business Conclusion

{conclusion}

Because the dataset is small, this result should be treated as directional evidence. The business should validate the pattern on a larger customer dataset before making budget-heavy campaign decisions.
"""
    SUMMARY_PATH.write_text(content, encoding="utf-8")
    print(f"Saved hypothesis summary to {SUMMARY_PATH}")


if __name__ == "__main__":
    main()
