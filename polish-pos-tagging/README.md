# Polish part-of-speech tagging

I parsed a Polish corpus in XML and built a seven-position window around each target token. The baseline uses nearby word forms and compares Gaussian Naive Bayes with a decision tree. A second notebook swaps the surrounding word forms for their reference POS tags and drops one context position at a time to explore its contribution. The target labels use the prefix of each POS annotation. [PolEval 2017 tasks](https://2017.poleval.pl/index.php/tasks/)

| Experiment | Inputs at prediction time |
| --- | --- |
| [Word-form context](Code/token-context.ipynb) | Target word and up to three neighboring word forms on each side |
| [Reference-tag context](Code/gold-tag-context.ipynb) | Target word and neighboring gold POS tags from the corpus |

The reference-tag experiment assumes access to gold labels for neighboring words, so it describes a controlled feature experiment. Both notebooks historically fitted encoders separately on each split, which can give the same token or tag different numeric IDs. A fair comparison would share a training-fitted encoding and use predicted tags if neighboring tags were needed on raw text.

## Run the notebooks

Install JupyterLab, `numpy`, `pandas`, `scikit-learn`, and `nltk`. From the original project, place the XML files at the paths below and run a notebook from `Code/`.

```text
Data/train.xml/train.xml
Data/validate.xml/validate.xml
Data/test-full-1.xml/test.xml
```
