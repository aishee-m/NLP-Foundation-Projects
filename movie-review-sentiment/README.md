# Movie review sentiment

I explored whether word choice could distinguish positive from negative movie reviews. I used Pang and Lee’s polarity dataset v2.0, which contains 1,000 positive and 1,000 negative reviews. [Cornell Movie Review Data](https://www.cs.cornell.edu/people/pabo/movie-review-data/)

## Evaluation

I compared four baselines on the same five stratified folds. Each text model fits its own vocabulary and any IDF weights using only the training fold. I report mean accuracy and mean macro F1, which gives positive and negative reviews equal weight in the score.

| Model | Mean accuracy | Mean macro F1 |
| --- | ---: | ---: |
| Most frequent class | 50.00% | 33.33% |
| Word counts + multinomial Naive Bayes | 81.40% | 81.39% |
| Unigram TF-IDF + logistic regression | **82.40%** | **82.40%** |
| Unigram and bigram TF-IDF + logistic regression | 80.45% | 80.33% |

![Unigram TF-IDF with logistic regression had the highest mean macro F1 among the four evaluated baselines](figures/baseline-comparison.png)

Unigram TF-IDF with logistic regression led on this corpus. Adding word bigrams with the same classifier lowered mean macro F1 by 2.07 percentage points under these settings. I ran this cross-validation on one dataset using scikit-learn 1.5.2.

## Original experiments

I explored lemmatization, POS tagging, named-entity removal, and emotion-lexicon features in the original notebook. Its classifier loop used the baseline matrix even when a different matrix was passed in, so the original outputs cannot establish which of those features helped. The evaluation above makes a narrower comparison with each representation connected to its own pipeline. [Original exploration notebook](Code/original-exploration.ipynb) · [NRC Emotion Lexicon](https://saifmohammad.com/WebPages/NRC-Emotion-Lexicon-b4-email.htm)

## Run the evaluation

Download and extract polarity dataset v2.0 and place its `txt_sentoken` directory under `Data/`. From this project folder, run these commands. You can also pass the path to an existing `txt_sentoken` directory. [Corpus download](https://www.cs.cornell.edu/people/pabo/movie-review-data/)

```sh
python -m pip install scikit-learn
python evaluate.py Data/txt_sentoken
```
