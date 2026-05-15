# Hypothesis Testing Summary

## Business Hypothesis

Customers with salary greater than or equal to the median salary have higher purchase amounts than customers below the median salary.

## Test Design

- Test: Welch two-sample t-test
- Group 1: salary >= median salary (48,000.00)
- Group 2: salary < median salary (48,000.00)
- Null hypothesis: both groups have the same average purchase amount.
- Alternative hypothesis: the groups have different average purchase amounts.

## Results

| Metric | Value |
| --- | ---: |
| High-salary group mean purchase | 2,683.33 |
| Lower-salary group mean purchase | 2,675.00 |
| Difference in means | 8.33 |
| t-statistic | 0.0232 |
| p-value | 0.9820 |
| 95% confidence interval, lower | -1,598.35 |
| 95% confidence interval, upper | 1,615.02 |

## Business Conclusion

The sample does not show a statistically significant difference at the 5% level.

Because the dataset is small, this result should be treated as directional evidence. The business should validate the pattern on a larger customer dataset before making budget-heavy campaign decisions.
