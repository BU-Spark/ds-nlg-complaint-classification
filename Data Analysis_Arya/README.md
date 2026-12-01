## Complaint Classification Analysis

Compares LLM-generated complaint classifications with original Boston Police Department (BPD) classifications to identify potential classification discrepancies, examine severity patterns, 
and explore linguistic similarities across complaint categories.

The analysis uses `combined_classification_cleaned_df.csv`, which contains original BPD allegations, complaint narratives, LLM-generated allegations, severity classifications, and supporting quotes.

### Data Analysis

- **Severity Distribution:** Distribution of complaints across severity levels and sublevels.

- **Allegation Distribution:** Frequency of LLM-classified allegations and comparison with BPD classifications.

- **Additional LLM Allegations:** Identification of allegations classified by the LLM but not explicitly lassified by BPD, including their severity distributions.

- **Word and Phrase Analysis:** Comparison of common unigrams and bigrams across severity levels.

- **Keyword Concept Analysis:** Prevalence of misconduct-related concepts across severity levels using keywords from the preliminary language analysis.

- **Cosine Similarity:** Measurement of linguistic similarities between complaint narratives and BPD-classified use-of-force and biased-policing complaints.

- **t-SNE Visualization:** Two-dimensional projection of complaint quotes to explore linguistic clustering across severity levels and BPD classifications.

- **Neighborhood Overlap Analysis:** Quantification of linguistic overlap between lower-severity complaints and BPD reference complaints using k-nearest neighbors, with a sensitivity analysis across neighborhood sizes.

### How to Run

1. Open `complaint_analysis.ipynb`.
2. Ensure `combined_classification_cleaned_df.csv` is in the same directory as the notebook.
3. Install the required Python libraries:

   pip install pandas numpy matplotlib seaborn scikit-learn
   pip install scikit-learn

4. Select appropriate Python kernel.
5. Run all notebook cells sequentially from top to bottom.

### Related Files

- `combined_classification_cleaned_df.csv`: Input dataset.
- `classified_merged.ipynb`: Dataset merging and preprocessing.
- `../Preliminary Language Analysis/analysis.ipynb`: Source of misconduct-related keyword definitions.

### Interpretation and Limitations

The analysis identifies potential classification discrepancies and linguistic patterns that may need further investigation. Additional LLM allegations, cosine similarity, and clustering results do not independently establish misclassification, but serve as a way to better understand the data. Results should be interpreted with the severity rubric and manual complaint review.