# Data Flow

1. Input: sample CSV or topic string.
2. Research task uses dataset/tool context.
3. Analysis task consumes researcher context.
4. Writer consumes research and analysis context.
5. Output: Markdown report or API task result.
6. ML flow: CSV -> cleaning -> feature engineering -> split -> pipeline preprocessing -> models -> Joblib artifacts.
