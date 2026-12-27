
# Employee Sentiment Analysis

## Run

    pip install -r requirements.txt
Put the dataset at `data/test.xlsx` (or `.csv`), then run `main.ipynb` from the top.

## Top three positive (total across all months)

1. lydia.delgado (+157)
2. john.arnold (+155)
3. patti.thompson (+139)

## Top three negative (lowest totals)

1. kayne.coulter (+87)
2. rhonda.denton (+95)
3. bobette.riner (+101)

Monthly rankings are in the report and notebook.

## Flight risks (4+ negative messages in 30 days)

- bobette.riner (first flagged 2011-04-17, peak 4)
- eric.bass (first flagged 2011-05-17, peak 4)
- kayne.coulter (first flagged 2010-04-25, peak 4)

## Key insights

- 61.6% of messages are Positive, 31.8% Neutral and 6.6% Negative.
- Only 3 of 240 employee-months have a negative score, so 'bottom three' mostly means least positive.
- Message count alone gives test R2 0.71; all features give 0.68. The score is a sum, so it rises with volume.
- 3 of 10 employees meet the flight-risk rule. It counts negatives only and does not adjust for volume.
- Labels are lexicon-based and unvalidated: a review of sampled Negative messages found routine notices and banter among them. At a 0.10 threshold 2 employees are flagged and at 0.02 6.

## Recommendations

- Treat a flag as a prompt for a supportive check-in, not as evidence that someone will leave, and not as a basis for any employment decision.
- Validate the labels against a hand-labelled sample before acting on results.
- Track negative share alongside the raw score, so high-volume senders are not favoured.
