# Temporal expression extraction

I built a rule-based extractor for dates, weekday references, clock times, and holidays. The notebook uses regular expressions to find candidate spans, then uses their character offsets to discard shorter matches contained in a longer one. A full match such as **Friday, December 31st, 2021** can cover the weekday and the year in a single span.

| Sample text | Extracted span |
| --- | --- |
| The kickoff is on Friday, December 31st, 2021. | `Friday, December 31st, 2021` |
| The next meeting is on 01/12/2022. | `01/12/2022` |
| I can call at 2pm on Friday. | `2pm on Friday` |
| We will revisit this after Labor Day. | `Labor Day` |

The output preserves the surface text. A separate normalization step would be needed to resolve ambiguous numeric dates or convert relative references into calendar dates. The notebook writes matches in pattern traversal order.

Open [the extraction notebook](Code/extract-temporal-expressions.ipynb) in JupyterLab and run all cells. It uses Python’s built-in `re` module. [Sample input](Data/Input/input.txt) · [Generated output](Data/Output/output.txt)
