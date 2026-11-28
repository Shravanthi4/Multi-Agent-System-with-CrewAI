# Model Performance

The target is `market_demand`: Low, Medium, or High. It is meaningful for a synthetic market-demand classification exercise.

Metrics in the test set:
- Accuracy: percentage of all predictions that are correct.
- Precision: among predicted positive cases, how many are correct.
- Recall: among actual positive cases, how many are found.
- F1-score: balance between precision and recall.
- Macro metrics treat every class equally.

For this project, macro F1 is a useful primary metric because it prevents a larger class from dominating, but the final interpretation must remain cautious due to the 30-record synthetic dataset.

## Limitation
No performance conclusion should be claimed until `train_models.py` is executed and the exact metrics are appended below.
