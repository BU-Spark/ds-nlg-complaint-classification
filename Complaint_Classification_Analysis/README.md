## Complaint Classification Analysis (Severity Allegation and Language Analysis)

This notebook compares the LLM-generated complaint classifications with original Boston Police Department (BPD) classifications to identify potential classification discrepancies, examine severity patterns, and explore linguistic similarities across complaint categories.

The analysis uses `combined_classification_cleaned_df.csv`, which contains original BPD allegations, complaint narratives, LLM-generated allegations, severity classifications, and supporting quotes.

### Classification Mapping and Methodology

This section describes the methodology used to standardize BPD and LLM allegation classifications, map original BPD allegations to the developed severity rubric, identify potential classification discrepancies, and analyze linguistic similarities across complaints.

#### 1. Data Preparation and Allegation Standardization

- **Allegation Separation:** The pipe-separated BPD and LLM allegation fields (`allegation_standardized` and `alg_names`) are split into individual labels and stored as sets (`bpd_allegations` and `llm_allegations`).
- **Label Standardization:** Equivalent allegation labels are harmonized using a `label_mapping` dictionary. For example, `BIAS-Free Policing Policy` is standardized as `Bias / Discriminatory Treatment`. This ensures consistent comparisons between BPD and LLM classifications.
- **Severity Extraction:** The LLM-assigned severity sublevel is extracted from the `sev` column. The leading number determines the overall severity level (Level 1, 2, or 3).

#### 2. BPD Allegation-to-Severity Mapping

To compare original BPD classifications against the LLM-assigned severity rubric, a `bpd_severity_mapping` dictionary assigns each standardized BPD allegation a corresponding severity level.

| Standardized BPD Allegation | Assigned Severity |
|---|---|
| Self Identification | Level 1 |
| Alcohol off Duty | Level 1 |
| Respectful Treatment | Level 2 |
| Harassment | Level 2 |
| Bias / Discriminatory Treatment | Level 2 |
| Neglect of Duty / Unreasonable Judgment | Level 2 |
| Use of Force | Level 3 |

**Mapping Methodology:**

1. Each BPD allegation associated with a complaint is checked against the `bpd_severity_mapping` dictionary.
2. The corresponding severity level is retrieved through a dictionary lookup.
3. If a complaint contains multiple mapped allegations, the highest severity level (`max()`) is selected as the overall BPD severity.
4. If none of the allegations has a corresponding mapping, the BPD severity is recorded as missing (`NaN`).

For example, if a complaint contains both `Respectful Treatment` (Level 2) and `Use of Force` (Level 3), the complaint is assigned Level 3 because it reflects the highest mapped severity.

BPD allegations that are not included in the dictionary are identified as unmapped. Complaints containing unmapped allegations are flagged for manual review rather than included in definitive severity comparisons.

#### 3. BPD Allegation-to-Severity Sublevel Mapping

A separate `bpd_sublevel_mapping` dictionary connects standardized BPD allegations to the more detailed severity rubric sublevels (1.1–3.3).

| Standardized BPD Allegation | Mapped Severity Sublevel(s) |
|---|---|
| Self Identification | 1.1, 1.2, 1.3, 1.4, 1.5 |
| Alcohol off Duty | 1.1, 1.2, 1.3, 1.4, 1.5 |
| Respectful Treatment | 2.1 |
| Harassment | 2.3 |
| Bias / Discriminatory Treatment | 2.3 |
| Neglect of Duty / Unreasonable Judgment | 2.4 |
| Use of Force | 3.1, 3.2, 3.3 |

Some BPD allegations do not have a definitive sublevel mapping because they do not correspond directly to a specific category within the severity rubric. For example, allegations such as `Conduct Unbecoming`, `Search / Handcuff Procedures`, `Abuse of Process`, `Prisoner Care`, `Conformance to Laws`, and `Conflicts / Off-Duty Situations` are not assigned specific sublevels. These allegations are treated as unmapped during the sublevel comparison process and may require manual review rather than being assigned an assumed severity sublevel.

Additionally, some BPD allegations correspond to multiple possible sublevels because the original classification does not provide enough detail to determine a single specific sublevel. For example, `Use of Force` maps to all three Level 3 sublevels.

**Sublevel Comparison Methodology:**

1. Retrieve the possible severity sublevels associated with each BPD allegation using `bpd_sublevel_mapping`.
2. Combine all mapped sublevels into a single set for each complaint.
3. Extract the LLM-assigned sublevel from the `sev` column.
4. Compare the LLM sublevel against the set of possible BPD sublevels.
5. Classify the result as compatible, a potential mismatch, or requiring manual review.

The following comparison categories are used:

- **Compatible Sublevel:** The LLM-assigned sublevel appears within the set of possible BPD sublevels.
- **BPD Lower Severity:** The LLM assigns a higher overall severity level than the highest mapped BPD sublevel.
- **BPD Higher Severity:** The mapped BPD allegations reflect a higher overall severity level than the LLM classification.
- **Same Level, Different Sublevel:** Both classifications fall within the same overall severity level but differ in their specific sublevels.
- **Different Severity Level:** The classifications differ in severity without meeting the preceding conditions.
- **Requires Manual Review:** The LLM classification is missing or invalid, no mapped BPD sublevels are available, or an unmapped BPD allegation prevents a definitive comparison.

#### 4. Severity Level Mismatch Analysis

This analysis compares the overall severity level assigned by the LLM against the highest severity level reflected in the original BPD allegations.

The LLM severity is extracted from the `sev` column, while the BPD severity is calculated using `bpd_severity_mapping`.

The difference is calculated as:

`severity_difference = rubric_severity - bpd_severity`

The resulting mismatch categories are:

| Condition | Classification | Interpretation |
|---|---|---|
| Difference > 0 | BPD Lower Severity | LLM assigns a higher severity level than BPD. |
| Difference < 0 | BPD Higher Severity | BPD allegations reflect a higher severity level than the LLM. |
| Difference = 0 | Same Severity Level | Both classifications assign the same severity level. |

Complaints are excluded from definitive comparisons and categorized as `Requires Manual Review` if the LLM severity is missing or invalid, the BPD severity cannot be determined, or any BPD allegation remains unmapped.

#### 5. Additional LLM Allegation Analysis

To identify allegations recognized by the LLM but not explicitly assigned by BPD, two sets of standardized allegations are compared.

The analysis first creates a comparable subset containing complaints with at least one BPD allegation, no `UNMAPPED` BPD labels, and at least one LLM allegation.

Additional allegations are identified using set difference:

`additional_allegations = llm_allegations - bpd_allegations`

This identifies allegations present in the LLM classification but absent from the original BPD classification.

The analysis then:

- Counts the number of additional allegations identified for each complaint.
- Identifies complaints containing at least one additional allegation.
- Calculates the percentage of complaints with additional allegations across severity levels.
- Identifies the most frequently occurring additional allegations overall and within each severity level.
- Examines additional allegations specifically within Level 3 complaints.

A separate use-of-force analysis identifies all complaints where the LLM classified `Use of Force`, but BPD did not explicitly assign that allegation. These cases include both comparable complaints and complaints with incomplete or ambiguous BPD mappings. A `requires_mapping_review` flag distinguishes cases that need further review.

#### 6. Targeted Additional Allegation Analysis

Examines additional allegations identified by the LLM that were not explicitly assigned by BPD, focusing on `Use of Force`, `Bias / Discriminatory Treatment`, and `Conduct Unbecoming`.

- Identifies complaints where the LLM assigned one of these allegations but BPD did not explicitly assign the same allegation.
- Groups additional allegations by their assigned severity level to examine how frequently they appear across different severity categories.
- Calculates the frequency of each additional allegation and identifies the most common additional classifications.
- Examines whether allegations typically associated with more serious misconduct, particularly use of force and biased policing, appear in complaints assigned lower severity levels.
- Uses frequency tables and visualizations, including heatmaps, to highlight patterns in additional LLM classifications across severity levels.

This analysis helps identify potential differences in how BPD and the LLM interpret complaint narratives and which additional allegations may warrant further investigation.

#### 7. Linguistic Analysis Methods

**Word and Phrase Frequency Analysis**

Uses word and two-word phrase frequencies to examine differences in complaint language across severity levels. Unigrams and bigrams are used to identify commonly occurring words and phrases within each category.

**Keyword Concept Analysis**

Examines the prevalence of misconduct-related concepts across severity levels using keyword definitions developed in the preliminary language analysis.

**Cosine Similarity Analysis**

Uses TF-IDF vectorization to represent complaint narratives numerically and calculate cosine similarity between individual complaints and BPD reference complaint groups.

Two reference groups are created using complaints explicitly classified by BPD as:

- Use of Force
- Bias / Discriminatory Treatment

The average TF-IDF representation (centroid) of each reference group is calculated. Each complaint is then compared against both centroids to produce `force_similarity` and `bias_similarity` scores.

Complaints already explicitly classified by BPD as use of force or biased policing are excluded from the comparison dataset, along with complaints containing incomplete BPD allegation mappings. Higher similarity scores indicate greater linguistic overlap, not confirmation of equivalent misconduct.

**Group-Level Linguistic Similarity**

Compares the overall language used across severity levels against the two BPD reference groups. The analysis retains the 50 highest-weighted terms from each group's average TF-IDF representation before calculating cosine similarity between groups.

**t-SNE Visualization**

Uses TF-IDF vectorization of complaint quotes to create a two-dimensional representation of linguistic similarities.

- Quotes are vectorized using unigrams and bigrams, with a minimum document frequency of 3 and a maximum of 10,000 features.
- t-SNE reduces the resulting feature representations to two dimensions using a perplexity of 30 and a fixed random state of 42.
- Visualizations examine clustering by severity level, similarity to BPD reference complaints, and explicitly assigned BPD classifications.

**Nearest-Neighbor Overlap Analysis**

Uses k-nearest neighbors with cosine distance to examine whether lower-severity complaints are linguistically similar to complaints explicitly classified by BPD as use of force or biased policing.

- The analysis identifies the 15 nearest neighboring complaints for each reference complaint using the original TF-IDF vectors.
- Each complaint is removed from its own neighborhood before calculating overlap.
- The percentage of neighboring complaints classified as Level 1 or Level 2 is calculated.
- Observed overlap is compared against an expected baseline based on the overall prevalence of lower-severity complaints.
- An overlap ratio is calculated to determine whether lower-severity complaints appear more frequently among the nearest neighbors than expected.

These results help identify complaints that may warrant additional investigation based on linguistic similarity.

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

1. Open `severity_allegation_and_language_analysis.ipynb`.
2. Ensure `combined_classification_cleaned_df.csv` is available in the `../LLM Classification/` directory or update the file path in the notebook.
3. Install the required Python libraries:

  ```bash
   pip install -r requirements.txt
   ```

4. Select appropriate Python kernel.
5. Run all notebook cells sequentially from top to bottom.
6. The exported datasets and analysis results will be saved in the analysis_exports/ directory, which is automatically created when running the notebook.

### Related Files

- `severity_allegation_and_language_analysis.ipynb`: Main severity allegation and language analysis notebook.
- `combined_classification_cleaned_df.csv`: Input dataset.
- `classified_merged.ipynb`: Dataset merging and preprocessing.
- `../Preliminary Language Analysis/analysis.ipynb`: Source of misconduct-related keyword definitions.
- `requirements.txt`: Required Python packages for reproducing the analysis.
- `analysis_exports/`: Exported complaint-level datasets and analysis summary tables for stakeholder review.

### Interpretation and Limitations

The analysis identifies potential classification discrepancies and linguistic patterns that may warrant further investigation. Additional LLM allegations, severity mismatches, cosine similarity scores, and t-SNE visualizations help identify differences between LLM-generated and original BPD classifications but do not independently establish misclassification or misconduct.

The mapping between original BPD allegations and severity rubric levels and sublevels is preliminary and reflects the project's interpretation of the BPD classifications. Some BPD allegations may correspond to multiple severity sublevels, while others may not have a direct equivalent within the rubric. When a complaint contains multiple mapped allegations, the highest mapped severity level is used for comparison. However, complaints with incomplete, unmapped, or ambiguous allegations are flagged for manual review because these classifications may affect the interpretation of the complaint.

Additionally, linguistic similarity measures reflect similarities in language rather than confirmation of equivalent misconduct. All findings should be considered alongside the original BPD classifications, complaint narratives, severity rubric, and manual complaint review.