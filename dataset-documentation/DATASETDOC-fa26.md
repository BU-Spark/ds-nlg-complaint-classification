***Project Information*** 

* What is the project name?  
  * National Lawyer Guild: Complaint Classification 
* What is the link to your project’s GitHub repository?   
  * [NLG Complaints Classification GitHub](https://github.com/BU-Spark/ds-nlg-complaint-classification)   
* What is the link to your project’s Google Drive folder? \*\**This should be a Spark\! Owned Google Drive folder \- please contact your PM if you do not have access\*\**  
  * [Drive](https://drive.google.com/drive/u/0/folders/1sFipwilSCB-E40I4rGQ7r_2Jq9igWS50)   
* In your own words, what is this project about? What is the goal of this project?   
  * This project tries to identify police complaints where procedual language and missclassification may have minimized severity. Currently, lawyers at the NLG have to manually go through cases and determine severity and wherether further action needs to be taken. With this project lawyers only have to go thorugh a list of potential missclassifications which streamlines the process and saves lawyers significant time to work on complaints with minimization of severity. 
* Who is the client for the project?  
  * National Lawyers Guild Massachusetts Chapter  
* Who are the client contacts for the project?  
  * Lisa Gordon gordonresearchconsulting@gmail.com 
* What class was this project part of?  
  * DS539

***Dataset Information***

* What data sets did you use in your project? Please provide a link to the data sets, this could be a link to a folder in your GitHub Repo, Spark\! owned Google Drive Folder for this project, or a path on the SCC, etc.  
  * [combined_classfication_cleaned_df.csv](https://github.com/BU-Spark/ds-nlg-complaint-classification/blob/ejl/LLM%20Classification/combined_classification_cleaned_df.csv)   
* Please provide a link to any data dictionaries for the datasets in this project. If one does not exist, please create a data dictionary for the datasets used in this project. **(Example of data dictionary)**   
* What keywords or tags would you attach to the data set?  
  * Complaints
  * Policing
  * Civic Tech
  * Text Classification

*The following questions pertain to the datasets you used in your project.*   
*Motivation* 

* For what purpose was the dataset created? Was there a specific task in mind? Was there a specific gap that needed to be filled? Please provide a description.   
  * The main purpose for using these datasets was to create one comprehensive dataset spanning 2011-2026. That dataset can be found under `LLM Classification/combined_classification_cleaned_df.csv`. We created this dataset as part of our final deliverables as well as to continue classification and analysis. We used this dataset to create the final list of complaints that may have been misclassified 

*Composition*

* What do the instances that comprise the dataset represent (e.g., documents, photos, people, countries)? Are there multiple types of instances (e.g., movies, users, and ratings; people and interactions between them; nodes and edges)? What is the format of the instances (e.g., image data, text data, tabular data, audio data, video data, time series, graph data, geospatial data, multimodal (please specify), etc.)? Please provide a description.   
  * The instances (rows) represent complaints.  
  * There is only two type of instance one is an internal investigations complaint and the other is a citizen complaint.   
  * Tabular data.  
* How many instances are there in total (of each type, if appropriate)?  
  * There are 3114 instances.  
* Does the dataset contain all possible instances or is it a sample (not necessarily random) of instances from a larger set? If the dataset is a sample, then what is the larger set? Is the sample representative of the larger set? If so, please describe how this representativeness was validated/verified. If it is not representative of the larger set, please describe why not (e.g., to cover a more diverse range of instances, because instances were withheld or unavailable).  
  * The dataset contains all complaints from 2011-2026. That is all the data transformed from PDF to csv/xlxs currently available. However the dataset will continue to grow as complaints come in in 2026 as well as before 2011  
* What data does each instance represent? “Raw” data (e.g., unprocessed text or images) or features? In either case, please provide a description.   
  * Columns include: ia_no,incident_type_x,received_date_x,occurred_date_x,allegation_x,finding_x,disposition_x,label,narrative_x,narrative_y,Off: Title/rank,Off: First name,Off: Last name,Act: Action taken,Action taken date,Days or hours suspended,Disposition,Priority,Occurred date,clean_name,Off: Employee ID Number,Act: Days/hours suspended,allegation_standardized,bias_label,alg,alg_names,sev,conf,lang,quote,problems
* Is there any information missing from individual instances? If so, please provide a description, explaining why this information is missing (e.g., because it was unavailable). This does not include intentionally removed information, but might include redacted text.   
  * information on officer first and last name, employee number as well as received date, occurance date, and various consequences like days/hours suspended is not available for the 2011-2020 data. This information was not necessary for our analysis   
* Are there recommended data splits (e.g., training, development/validation, testing)? If so, please provide a description of these splits, explaining the rationale behind them  
  * No traditional data splits. We asked our client to manually code 25 cases to compare them to the LLM output and improve our prompt
* Are there any errors, sources of noise, or redundancies in the dataset? If so, please provide a description.   
  * There may be missing complaints that were not in the source datasets.
* Is the dataset self-contained, or does it link to or otherwise rely on external resources (e.g., websites, tweets, other datasets)? If it links to or relies on external resources,   
  * The data is self-contained 
  * Are there guarantees that they will exist, and remain constant, over time;  
    * Yes, more data may be added as it becomes available
  * Are there official archival versions of the complete dataset (i.e., including the external resources as they existed at the time the dataset was created)?  
    * Spark! should have access to all of the original data files as they were created by Spark!.  
  * Are there any restrictions (e.g., licenses, fees) associated with any of the external resources that might apply to a dataset consumer? Please provide descriptions of all external resources and any restrictions associated with them, as well as links or other access points as appropriate.   
    * No restrictions.  
* Does the dataset contain data that might be considered confidential (e.g., data that is protected by legal privilege or by doctor-patient confidentiality, data that includes the content of individuals’ non-public communications)? If so, please provide a description.   
  * There may be personal information like office name, empployee id and personal informatio in the complaint description however this is public data so it cannot necessarily be considered confidentical.  
* Does the dataset contain data that, if viewed directly, might be offensive, insulting, threatening, or might otherwise cause anxiety? If so, please describe why.   
  * No, unless some complaints are triggering. 
* Is it possible to identify individuals (i.e., one or more natural persons), either directly or indirectly (i.e., in combination with other data) from the dataset? If so, please describe how.   
  * Yes through officer first and last name and their employee id.   
* Dataset Snapshot, if there are multiple datasets please include multiple tables for each dataset. 
  * below are the three input and the two output datasets. Intermediate datasets include the converted versions of `COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024 (1).xlxs` called `cleaned_complaints_2019.csv` and of `Mikaela McSharry MuckRock B2026-519.xlxs` called `2020_2026_exploded.csv` as well as the combined but uncollapsed version of `all_complaints_collapsed.csv` called `combined_classifaction_cleaned_df.csv` and a sample of 25 of that called `sample_complaints.csv`

**Input Dataset:**\
`COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024 (1).xlxs`
| Size of dataset | 532 KB |
| :---- | :---- |
| Number of instances | 2170 |
| Number of fields  | 16 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |

`iad_extracted_with_youth_labels_scrubbed.csv`
| Size of dataset | 5.1 MB |
| :---- | :---- |
| Number of instances | 5831 |
| Number of fields  | 9 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |

`Mikaela McSharry MuckRock B2026-519.xlxs`
| Size of dataset | 288 KB |
| :---- | :---- |
| Number of instances | 427 |
| Number of fields  | 12 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |

\
 **combined dataset before classification:**\
`all_complaints_collapsed.csv`
| Size of dataset | 4.32 MB |
| :---- | :---- |
| Number of instances | 3114 |
| Number of fields  | 24 |
| Labeled classes (for classification tasks) | 1 (`allegation_x`) |
| Number of labels (for classification tasks) | 71 |

\
**final dataset including classifcation:**\
`combined_classfied_cleaned_df.csv`
| Size of dataset | 4.7 MB |
| :---- | :---- |
| Number of instances | 3114 |
| Number of fields  | 31 |
| Labeled classes (for classification tasks) | 1 (`allegation_x`)|
| Number of labels (for classification tasks) | 71 |

\
*Collection Process*

* What mechanisms or procedures were used to collect the data (e.g., API, artificially generated, crowdsourced \- paid, crowdsourced \- volunteer, scraped or crawled, survey, forms, or polls, taken from other existing datasets, provided by the client, etc)? How were these mechanisms or procedures validated?  
  * we used offical complaints data from the Boston Police Department sourced and converted by Spark!  
* If the dataset is a sample from a larger set, what was the sampling strategy (e.g., deterministic, probabilistic with specific sampling probabilities)?  
  * N/a  
* Over what timeframe was the data collected? Does this timeframe match the creation timeframe of the data associated with the instances (e.g., recent crawl of old news articles)? If not, please describe the timeframe in which the data associated with the instances was created.   
  * This dataset includes 2011-2026

*Preprocessing/cleaning/labeling* 

* Was any preprocessing/cleaning/labeling of the data done (e.g., discretization or bucketing, tokenization, part-of-speech tagging, SIFT feature extraction, removal of instances, processing of missing values)? If so, please provide a description. If not, you may skip the remaining questions in this section.   
  * We created the one comprehensive dataset using the provided datasets in the first three tables above to create one comprehensive dataset. Read more about the process in the README in the Joining Datasets folder.   
* Were any transformations applied to the data (e.g., cleaning mismatched values, cleaning missing values, converting data types, data aggregation, dimensionality reduction, joining input sources, redaction or anonymization, etc.)? If so, please provide a description.   
  * We relabled the column names to standardize them throughout all three input datasets and standardized the allegations to make analysis more consistent
* Was the “raw” data saved in addition to the preprocessed/cleaned/labeled data (e.g., to support unanticipated future uses)? If so, please provide a link or other access point to the “raw” data, this could be a link to a folder in your GitHub Repo, Spark\! owned Google Drive Folder for this project, or a path on the SCC, etc.  
  * Yes the raw data is still the same. In this folder, [Input data](https://github.com/BU-Spark/ds-nlg-complaint-classification/tree/ejl/Joining%20Datasets/Data/Input%20Data). We used these to create the cleaned and standardized versions of the datasets. There are intermediate datasets that are listed above as intermediate datasets.    
* Is the code that was used to preprocess/clean the data available? If so, please provide a link to it (e.g., EDA notebook/EDA script in the GitHub repository).   
  * The following folder includes all of the code used to convert, join and clean the datasets[Joining Datasets](https://github.com/BU-Spark/ds-nlg-complaint-classification/tree/ejl/Joining%20Datasets) 

*Uses* 

* What tasks has the dataset been used for so far? Please provide a description.   
  * The dataset is used to create a list of potential complaints that have been missclassified and for analysis.   
* What (other) tasks or applications could the dataset be used for?   
  * The dataset can, if merged with more police office data, be used to analyse officer behavior in association with severity
  * predicting outcomes of cases bases on allegation and description 
* Is there anything about the composition of the dataset or the way it was collected and preprocessed/cleaned/labeled that might impact future uses?   
  * We did not include more officer level data/ did not merge with dataset that includes that kind of information. 
  * Data is no longer in allegation/narrative pairs. That is we have made the `ia_no` a primary key
* Are there tasks for which the dataset should not be used? If so, please provide a description.  
  * None.

*Distribution*

* Based on discussions with the client, what access type should this dataset be given (eg., Internal (Restricted), External Open Access, Other)?  
  * Open Access should be fine 

*Maintenance* 

* If others want to extend/augment/build on/contribute to the dataset, is there a mechanism for them to do so? If so, please provide a description or a link to the code.  
  * N/A

*Other*

* Is there any other additional information that you would like to provide that has not already been covered in other sections?  
  * None.
