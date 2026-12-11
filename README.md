# National Lawyers Guild: Complaint Classification

## 1. Intro

NLG is concerned that police violence may be minimized in Boston Police Department (BPD) complaint records through repetitive procedural language and broad allegation categories like "Conduct Unbecoming." This project looks for possible misclassification and minimization by comparing BPD's allegations with an independent LLM classification of each complaint.

We did this in three main steps.

1. Built one dataset of BPD Internal Affairs (IAD) complaints from 2011 to 2026, one row per case.
2. Built a severity framework based on what the complaint describes, not on the discipline the officer got.
3. Had an LLM code every complaint's allegations and severity without seeing BPD's labels, then compared its coding to BPD's.

Any case flagged by this work is a candidate for legal or investigative review, not a confirmed classification error.

## 2. Requirements

1. Python 3.9 or newer
2. Jupyter, through VS Code or JupyterLab
3. Python packages, installed with

```
pip install pandas numpy requests openpyxl matplotlib seaborn scipy scikit-learn statsmodels
```

4. An OpenRouter API key, only if you're rerunning the LLM classification. Never put the key in a notebook or commit it to GitHub.

The notebooks also use `os`, `re`, `json`, `time`, `getpass`, `difflib`, `hashlib`, and `collections`, but those come with Python, so you don't need to install them.

## 3. How to Run

1. Open the repo in VS Code.
2. Make sure all the input files are in `Joining Datasets/Data/Input Data/`.
3. In `Joining Datasets/`, run the notebooks in this order.
    1. `cleaning_2019_data.ipynb`
    2. `exploding_2020_2026_data.ipynb`
    3. `joining.ipynb`
4. Run `Preliminary Language Analysis/analysis.ipynb`.
5. Run `LLM Classification/llm_classification.ipynb`. You only need this to redo the LLM run, since the results are already saved in `llm_results/`.
6. Run `LLM Classification/classified_merged.ipynb` to join the LLM results back onto the complaints. This creates `LLM Classification/combined_classification_cleaned_df.csv`.
7. Run the analysis notebooks in `Complaint_Classification_Analysis/` and `Minimization_Analysis/`.

## 4. Cleaning + Merging Data

All of this happens in `Joining Datasets/`. The folder's README goes into more detail.

### Sources

| File | Years | Used for |
| --- | --- | --- |
| `iad_extracted_with_youth_labels_scrubbed.csv` | 2011 to 2020 (no 2019) | Main source for 2011 to 2019 |
| `COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024 (1).xlsx` | 2016 to 2020 | Only the 2019 rows, from a previous Spark! team's conversion |
| `Mikaela McSharry MuckRock B2026-519.xlsx` | 2020 to 2026 | Main source for 2020 to 2026 |

### Steps

1. **2019 records.** We kept only the 2019 rows from the converted file, cleaned the narrative text so it exports cleanly to CSV, and renamed the columns to match the other files.
2. **2020 to 2026 records.** One record can list several allegations, so we exploded the rows so each row is one allegation and narrative pair. We cleaned the narratives and matched the column names the same way.
3. **The 2020 overlap.** Both the 2011 to 2020 file and the 2020 to 2026 file have 2020 complaints, but neither has all of them. We removed every 2020 row from the older file and added back only the 2020 cases missing from the newer one, so each complaint appears once.
4. **Cleaning.** We removed duplicate rows and any row missing an allegation, a narrative, or a case number (`ia_no`).
5. **Standardizing allegations.** Many labels meant the same thing but were spelled differently or had extra parts like "(2 counts)." We mapped them into 71 standard labels. For example, "neg.duty/unreasonable judge" and "neg.duty/unreasonable judge bias" both became "Neglect of Duty / Unreasonable Judgment." The original labels are kept in a reference column, so check it to see which labels were merged.
6. **One row per case.** We collapsed the data so each `ia_no` appears once, with multiple allegations joined by " | ".
7. **LLM input.** We removed the outcome, finding, disposition, officer, and category columns. The LLM only gets the case number and the narrative, so its coding is blind to how BPD labeled the case.

The final LLM input has 3,113 cases.

## 5. EDA

Early exploration is in `Preliminary Language Analysis/analysis.ipynb`. It looks at the share of citizen complaints versus internal investigations and the words and phrases that show up most in the narratives. The keyword lists from this notebook are reused in the final analysis.

The first part of `Minimization_Analysis/` is also EDA on the classified data, like allegation counts from BPD versus the LLM.

## 6. Severity Framework

The framework scores how serious the alleged conduct is, based only on what the complaint describes. It doesn't use findings or discipline, since few officers are ever seriously disciplined. If more than one level fits, the highest one wins.

You can find the framework in `Severity Framework/`.

## 7. LLM Classification Methodology

Full details are in `LLM Classification/README.md`.

1. **Prompt.** One blind prompt codes each case in a single pass. The model acts as a neutral coder and returns 1 to 3 allegations from 57 grouped allegations, one severity code, a confidence score from 1 to 5, language tags (P for procedural, V for vague or minimized, G for garbled), and a quote of up to 12 words copied exactly from the narrative.
2. **Main rules.** Score the conduct as alleged, whether or not it was proven. Severity comes from the conduct, not the allegation. Who wrote the narrative and the identity of anyone in it can't change the coding.
3. **Model choice.** We tested six models on a 15-case sample, each once with 1 case per call and once with 15 per call. Claude Sonnet 5.5 at 15 cases per call made no rubric mistakes and gave the same answers both ways, at about a third of the price of the other top model.
4. **Full run.** 3,113 cases, 27 of them too short to send (marked UNCLEAR), with temperature 0, reasoning off, and prompt version `402f60b2`. The run cost $5.88.
5. **Checks.** Every answer is checked for valid codes and for a quote that actually appears in the narrative. Only 25 cases got flagged, all for small quote differences.
6. **Output.** `LLM Classification/llm_results/results_llm_final_df.csv` has one row per case. The column definitions are in `LLM Classification/README.md`.

| Level | Cases | Share |
| --- | --- | --- |
| 1 Administrative | 806 | 26% |
| 2 Non-physical misconduct | 1,552 | 50% |
| 3 Physical contact or force | 629 | 20% |
| UNCLEAR | 126 | 4% |

## 8. List of Cases for Review

Below is a link to the final list of cases that was given to our client.

[Potentially minimized complaints (CSV)](Minimization_Analysis/potentially_minimized_complaints.csv)

## 9. Future Steps

1. **Check the LLM against people.** Hand-code a random sample and compare it to the LLM's scores before relying on the results.
2. **Bias swap test.** Change identity details (race, gender, names) in about 20 narratives, rerun them, and make sure the codes don't change.
3. **Confirm the review list with NLG.** Have the client review a batch of flagged and unflagged cases to see how often the flags are right and how many get missed.
4. **Recover full text.** Some narratives are cut off or garbled. The original PDFs, including the unconverted 2011 to 2018 file, may have the full wording.
5. **Officer histories.** The project description asks whether officers with severe allegations transferred or retired afterward. That still needs a roster or work history dataset joined to this one.
6. **Update the data.** Newer records requests can be run through the same pipeline. Use the same prompt version so results stay comparable, or rerun everything if the prompt changes.
