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

### Analysis Exports

The `analysis_exports/` directory contains CSV files of complaint-level analysis results. These files allow for easier interpretation of findings without running the notebook or reproducing the analysis.

Exports include:

- **`Combined_Cleaned_Dataset.csv`:** Complete combined and cleaned complaint dataset used throughout the analysis, including original BPD allegations, complaint narratives, LLM-generated allegations, severity classifications, and supporting quotes.

- **`Additional_Use_of_Force_All_Flagged_Cases.csv`:** All complaints where the LLM identified a use-of-force allegation that was not explicitly assigned by BPD. Includes complaints with incomplete or ambiguous BPD allegation mappings and a column indicating whether mapping review is required.

- **`Additional_Use_of_Force_Comparable_Cases.csv`:** Complaints where the LLM identified an additional use-of-force allegation, restricted to cases with sufficiently complete allegation classifications for direct comparison.

- **`All_Additional_LLM_Allegations.csv`:** Comparable complaints containing at least one additional allegation identified by the LLM but not explicitly assigned by BPD.

- **`Sublevel_Mismatch_Cases.csv`:** Complaints with potential discrepancies between LLM-assigned severity rubric sublevels and mapped BPD allegations, including mismatches across severity levels and within the same severity level.

- **`Sublevel_Cases_Requiring_Manual_Review.csv`:** Complaints that cannot be definitively compared at the severity sublevel due to incomplete, unclear, or ambiguous classifications and mappings.

- **`Severity_Mismatch_Cases.csv`:** Complaints where the highest severity level reflected in the mapped BPD allegations is higher or lower than the LLM-assigned severity level. Includes the severity difference and mismatch type.

- **`Severity_Cases_Requiring_Manual_Review.csv`:** Complaints excluded from definitive severity level comparisons due to missing severity classifications or BPD allegations without a definitive severity mapping.

- **`Use_of_Force_Similarity.csv`:** Complaints ranked in descending order by cosine similarity between their narratives and the average textual representation of complaints explicitly classified by BPD as use of force.

- **`Biased_Policing_Similarity.csv`:** Complaints ranked in descending order by cosine similarity between their narratives and the average textual representation of complaints explicitly classified by BPD as biased policing.

Both linguistic similarity exports exclude complaints already explicitly classified by BPD as use of force or biased policing. Higher similarity scores indicate greater linguistic overlap and may help identify complaints that warrant further investigation.

### How to Run

1. Open `complaint_analysis.ipynb`.
2. Ensure `combined_classification_cleaned_df.csv` is available in the `../LLM Classification/` directory or update the file path in the notebook.
3. Install the required Python libraries:

  ```bash
   pip install -r requirements.txt
   ```

4. Select appropriate Python kernel.
5. Run all notebook cells sequentially from top to bottom.
6. The exported datasets and analysis results will be saved in the analysis_exports/ directory, which is automatically created when running the notebook.

### Related Files

- `complaint_analysis.ipynb`: Main complaint classification analysis notebook.
- `combined_classification_cleaned_df.csv`: Input dataset.
- `classified_merged.ipynb`: Dataset merging and preprocessing.
- `../Preliminary Language Analysis/analysis.ipynb`: Source of misconduct-related keyword definitions.
- `requirements.txt`: Required Python packages for reproducing the analysis.
- `analysis_exports/`: Exported complaint-level datasets and analysis summary tables for stakeholder review.

### Interpretation and Limitations

The analysis identifies potential classification discrepancies and linguistic patterns that may require further investigation. Additional LLM allegations, severity mismatches, cosine similarity, and clustering results do not independently establish misclassification but serve as a way to better understand the data.

The mapping between original BPD allegations and severity rubric levels and sublevels is preliminary. Some BPD allegations may correspond to multiple severity classifications, while others may not have a direct equivalent within the rubric. Complaints with incomplete or ambiguous mappings are identified for manual review.

Linguistic similarity reflects similarities in language rather than confirmation of equivalent misconduct. Results should be interpreted alongside the severity rubric, original BPD classifications, complaint narratives, and manual complaint review.