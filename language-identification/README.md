# Language identification with bigrams

I built a sentence-level classifier for English, French, and Italian. For each language, I counted adjacent characters or words, assigned scores to seen and unseen bigrams, and chose the language with the highest accumulated score. The third notebook explores a Good–Turing-inspired estimate for unseen bigrams.

| Model | Correct on the 300-sentence set | Accuracy |
| --- | ---: | ---: |
| [Character bigrams](Code/character-bigrams.ipynb) | 289 | 96.33% |
| [Word bigrams with add-one-style smoothing](Code/word-bigrams-add-one.ipynb) | 291 | 97.00% |
| [Word bigrams with Good–Turing-inspired smoothing](Code/word-bigrams-good-turing.ipynb) | 299 | 99.67% |

I rescored the saved predictions by comparing each sentence ID and language label after normalizing whitespace. This avoids counting line-ending differences as prediction errors. The results describe a fixed, closed-set task with three candidate languages and a single validation set.

![Character bigrams made 11 errors, add-one-style word bigrams made 9, and Good–Turing-inspired word bigrams made 1](figures/sentence-errors.png)

## Run the notebooks

From the original project, copy the three `LangId.train.*` files into `Data/Input/`, and copy `LangId.test` and `labels.sol` into `Data/Validation/`. Install JupyterLab and `pandas`, then open a notebook from `Code/` and run all cells. The word models can take several minutes to count bigrams. [Saved predictions](Data/Output/)
