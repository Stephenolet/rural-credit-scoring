# rural credit scoring

Fits a logistic model for reaching 90% repayment, evaluates a held-out split and exports ROC points, AUC and Brier score. Repayment is excluded from predictors. This is a teaching example, not a lending decision system.

All records and locations are fictional. This draft draws on the author's professional analytical approach. Review attribution and publication rights before release.

## Run

From this folder, run `python generate.py credit` then `Rscript analysis.R`. Base R is sufficient. Results are written to `outputs/`.
