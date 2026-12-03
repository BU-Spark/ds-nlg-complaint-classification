## Complaint Classification Analysis

Compares LLM-generated complaint classifications with original Boston Police Department (BPD) classifications to identify potential classification discrepancies, examine severity patterns, 
and explore linguistic similarities across complaint categories.

The analysis uses `combined_classification_cleaned_df.csv`, which contains original BPD allegations, complaint narratives, LLM-generated allegations, severity classifications, and supporting quotes.

### Data Analysis

- **Severity Distribution:** Distribution of complaints across severity levels and sublevels, including counts and percentages.

- **Allegation Distribution:** Frequency and percentage of LLM-classified allegations, including the most commonly identified allegations.

- **Additional LLM Allegations:** Identification of allegations classified by the LLM but not explicitly classified by BPD, including their distribution across severity levels and additional allegations within Level 3 complaints.

- **Severity Sublevel Mismatch Analysis:** Comparison of severity rubric sublevels (1.1–3.3) against original BPD allegations to identify potential classification discrepancies across all complaints. Includes mismatches between severity levels, mismatches within the same severity level, and complaints requiring manual review.

- **Severity Level Mismatch Analysis:** Comparison of rubric-assigned severity levels against the highest severity level reflected in the original BPD allegations. Identifies complaints where BPD classifications reflect higher or lower severity than the rubric classification.

- **Word and Phrase Analysis:** Comparison of common unigrams and bigrams across severity levels.

- **Keyword Concept Analysis:** Prevalence of misconduct-related concepts across severity levels using keywords from the preliminary language analysis.

- **Cosine Similarity:** Measurement of linguistic similarities between complaint narratives and BPD-classified use-of-force and biased-policing complaints. Includes complaint-level and group-level comparisons and identification of potential mismatches for further investigation.

- **t-SNE Visualization:** Two-dimensional projection of complaint quotes to explore linguistic clustering across severity levels and BPD classifications.

- **Neighborhood Overlap Analysis:** Quantification of linguistic overlap between lower-severity complaints and BPD reference complaints using k-nearest neighbors, with a sensitivity analysis across neighborhood sizes and comparison against an expected baseline.

- **Targeted Additional Allegation Analysis:** Examination of additional LLM-classified use-of-force, bias/discriminatory treatment, and conduct unbecoming allegations across severity levels.

### How to Run

1. Open `complaint_analysis.ipynb`.
2. Ensure `combined_classification_cleaned_df.csv` is available in the `../LLM Classification/` directory or update the file path in the notebook.
3. Install the required Python libraries:

  ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn
   ```

4. Select appropriate Python kernel.
5. Run all notebook cells sequentially from top to bottom.

### Related Files

- `combined_classification_cleaned_df.csv`: Input dataset.
- `classified_merged.ipynb`: Dataset merging and preprocessing.
- `../Preliminary Language Analysis/analysis.ipynb`: Source of misconduct-related keyword definitions.

### Interpretation and Limitations

The analysis identifies potential classification discrepancies and linguistic patterns that may require further investigation. Additional LLM allegations, severity mismatches, cosine similarity, and clustering results do not independently establish misclassification but serve as a way to better understand the data.

The mapping between original BPD allegations and severity rubric levels and sublevels is preliminary. Some BPD allegations may correspond to multiple severity classifications, while others may not have a direct equivalent within the rubric. Complaints with incomplete or ambiguous mappings are identified for manual review.

Linguistic similarity reflects similarities in language rather than confirmation of equivalent misconduct. Results should be interpreted alongside the severity rubric, original BPD classifications, complaint narratives, and manual complaint review.