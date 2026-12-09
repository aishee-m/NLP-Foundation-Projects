"""Compare document classifiers on the Pang and Lee polarity corpus."""

import argparse
from pathlib import Path

from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline


def load_reviews(directory):
    reviews, labels = [], []
    for label in ("neg", "pos"):
        files = sorted((directory / label).glob("cv*.txt"))
        if len(files) != 1000:
            raise ValueError(f"Expected 1,000 {label} reviews in {directory / label}, found {len(files)}")
        reviews.extend(path.read_text(encoding="latin-1") for path in files)
        labels.extend([label] * len(files))
    return reviews, labels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path, help="Path to the corpus's txt_sentoken directory")
    args = parser.parse_args()
    try:
        reviews, labels = load_reviews(args.data_dir)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    models = [
        ("Most frequent class", DummyClassifier(strategy="most_frequent")),
        ("Word counts + multinomial NB", make_pipeline(CountVectorizer(), MultinomialNB())),
        ("Unigram TF-IDF + logistic regression", make_pipeline(
            TfidfVectorizer(), LogisticRegression(max_iter=1000)
        )),
        ("Unigram/bigram TF-IDF + logistic regression", make_pipeline(
            TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(max_iter=1000)
        )),
    ]
    print("Model\tMean accuracy\tMean macro F1")
    for name, model in models:
        scores = cross_validate(
            model, reviews, labels, cv=folds, scoring=("accuracy", "f1_macro"), error_score="raise"
        )
        accuracy = scores["test_accuracy"].mean()
        f1 = scores["test_f1_macro"].mean()
        print(f"{name}\t{accuracy:.4f}\t{f1:.4f}")


if __name__ == "__main__":
    main()
