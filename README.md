# NLP Foundations Portfolio

I use this collection to explore how different representations of text change what a model can learn. The projects range from regular expressions for temporal phrases to n-gram language models, token-level classification, and sentiment analysis of full movie reviews.

## Featured project · Movie review sentiment

I compared a majority-class baseline, word counts with Naive Bayes, and two TF-IDF representations with logistic regression on 2,000 labeled reviews. Unigram TF-IDF with logistic regression scored highest at **82.4% mean macro F1**. Every model used the same five stratified folds, and each vectorizer was fit inside the training fold. [Sentiment project and evaluation](movie-review-sentiment/README.md)

![Mean macro F1 from five-fold cross-validation for four movie review classifiers](movie-review-sentiment/figures/baseline-comparison.png)

## Projects

| Project | What I explored | Methods |
| --- | --- | --- |
| [Movie review sentiment](movie-review-sentiment/README.md) | Which representations help classify positive and negative reviews? | Bag of words, TF-IDF, stratified cross-validation |
| [Language identification](language-identification/README.md) | How do character and word bigrams distinguish English, French, and Italian? | N-gram counts, smoothing, sentence-level accuracy |
| [Polish part-of-speech tagging](polish-pos-tagging/README.md) | How does the context around a token affect the tagger? | XML parsing, context windows, feature removal |
| [Temporal expression extraction](temporal-expression-extraction/README.md) | How can rules pick out dates, times, and holidays from prose? | Regular expressions, match spans, overlap handling |

Start with the sentiment evaluation or run the temporal extraction notebook with the included sample. The language and tagging write-ups explain where their notebooks expect the source data.

These projects grew out of my LING 406 work in computational linguistics.
