# BPD Complaint Classification Dataset: Documentation by File

`combined_classification_cleaned_df.csv`
| Column | Description |
|---|---|
| `ia_no` | Internal Affairs case number, format IADyyyy-nnnn. Unique within each file. Main join key. |
| `incident_type_x` | Type of case: Citizen complaint or Internal investigation. |
| `received_date_x` | Date the complaint was received. Mixed formats (M/D/YYYY and YYYY-MM-DD). |
| `occurred_date_x` | Date the incident occurred, M/D/YYYY.  |
| `allegation_x` | Allegations as recorded in the source |
| `finding_x` | Investigation outcome for each allegation |
| `disposition_x` | Overall case disposition|
| `label` | YES or NO|
| `narrative_x` | Main complaint or investigation narrative |
| `narrative_y` | Supplementary narrative |
| `Off: Title/rank` | Officer's title or rank |
| `Off: First name` | Officer's first name|
| `Off: Last name` | Officer's last name|
| `Act: Action taken` | Disciplinary action taken by BPD |
| `Days or hours suspended` | Suspension length from a separate source |
| `clean_name` | Normalized officer name key |
| `Off: Employee ID Number` | BPD employee ID. |
| `allegation_standardized` | Standardized allegation category string from the cleaning step |
| `bias_label` | True if the complaint carries a bias label |
| `alg` | LLM allegation classification as numeric codes |
| `alg_names` | Named version of `alg` |
| `sev` | Severity the LLM assigned under the severity framework that we created: 1.1 to 1.5 (Level 1), 2.1 to 2.4 (Level 2), 3.1 to 3.3 (Level 3), or UNCLEAR|
| `conf` | LLM confidence in its classification, 1 to 5 |
| `lang` | Type of language in the complaint. P = procedural or form-like wording. V = vague or minimized, leaves out what happened. G = garbled, cut off, or repeated text |
| `quote` | Excerpt from the narrative that supports the LLM classification |
| `problems` | Issues flagged during LLM processing |

---

###  beyond this we have defined all of the additional columns not defined above

---
`Additional_Use_of_Force_All_Flagged_Cases.csv`

| Column | Description |
|---|---|
| `requires_mapping_review` | True if a BPD allegation could not be mapped to the team's framework and the case needs a manual check |


`Additional_Use_of_Force_Comparable_Cases.csv`, `All_Additional_LLM_Allegations.csv`

| Column | Description |
|---|---|
| `additional_allegations` | Allegation categories beyond the main set for the case. |
| `num_additional` | Number of additional allegations |
| `has_additional` | True if the case has additional allegations. |



`Biased_Policing_Similarity.csv`, `Use_of_Force_Similarity.csv`

| Column | Description |
|---|---|
| `force_similarity` | Similarity between the narrative and the use-of-force reference cases |
| `bias_similarity` | Similarity between the narrative and the biased-policing reference cases |



`Severity_Cases_Requiring_Manual_Review.csv`, `Severity_Mismatch_Cases.csv`, `Sublevel_Cases_Requiring_Manual_Review.csv`, `Sublevel_Mismatch_Cases.csv`

| Column | Description |
|---|---|
| `rubric_severity` | Severity score from 1 to 3 from the team's rubric |
| `bpd_severity` | Severity score from 1 to 3 implied by BPD's allegation categories |
| `severity_difference` | `rubric_severity` minus `bpd_severity`. Positive means the rubric is more severe than BPD |
| `unmapped_bpd_allegations` | BPD allegation categories that could not be matched to the team's framework |
| `mismatch_type` | Always "Requires Manual Review" in this file |
