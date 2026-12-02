# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## 1. Laboratory Details

- **Module:** PUSL3205 – Large Language Models and Generative AI
- **Laboratory:** Lab 01
- **Title:** Sentiment Analysis Using Traditional Machine Learning
- **Topic:** Text Preprocessing, Bag of Words and Machine Learning
- **Programming Language:** Python

## 2. Objectives

The main objectives of this practical were to:

- Understand fundamental Natural Language Processing (NLP) concepts.
- Load and explore a sentiment-labelled text dataset.
- Apply text preprocessing techniques.
- Analyse positive and negative reviews using word frequency.
- Convert text into numerical features using Bag of Words.
- Train a Logistic Regression classification model.
- Evaluate model performance using classification metrics.
- Apply the trained model to classify new review sentences.

## Table of Contents

1. [Introduction](#3-introduction)
2. [Dataset Overview](#4-dataset-overview)
3. [Methodology and Implementation](#5-methodology-and-implementation)
   - [Dataset Loading and Exploration](#51-dataset-loading-and-exploration)
   - [Text Preprocessing](#52-text-preprocessing)
   - [Text Exploration and Word Frequency](#53-text-exploration-and-word-frequency)
   - [Dataset Splitting](#54-dataset-splitting)
   - [Bag of Words Representation](#55-bag-of-words-representation)
   - [Logistic Regression Training](#56-logistic-regression-training)
   - [Model Evaluation](#57-model-evaluation)
   - [New Sentence Predictions](#58-new-sentence-predictions)
4. [Implementation Pipeline](#6-implementation-pipeline)
5. [Results and Performance Analysis](#7-results-and-performance-analysis)
6. [Screenshots and Evidence](#8-screenshots-and-evidence)
7. [Model Configuration and Saved Artefacts](#9-model-configuration-and-saved-artefacts)
8. [Project Structure and File Descriptions](#10-project-structure-and-file-descriptions)
9. [How to Run the Project](#11-how-to-run-the-project)
10. [Observations and Discussion](#12-observations-and-discussion)
11. [Challenges, Limitations and Improvements](#13-challenges-limitations-and-improvements)
12. [Contributions](#14-contributions)
13. [Learning Outcomes](#15-learning-outcomes)
14. [Conclusion](#16-conclusion)
15. [References](#17-references)

---

## 3. Introduction

Sentiment analysis is a Natural Language Processing technique used to identify the emotional polarity expressed in textual data. It is commonly applied to customer reviews, product feedback and online opinions to understand whether a statement expresses positive or negative sentiment.

This practical demonstrates a traditional machine learning approach to sentiment classification. The implementation includes text preprocessing, dataset exploration, Bag of Words feature extraction and Logistic Regression classification.

## 4. Dataset Overview

The practical uses the **UCI Sentiment Labelled Sentences Dataset**, containing customer reviews collected from three sources:

- Amazon
- IMDb
- Yelp

Each review is assigned a sentiment label:

- `0` – Negative
- `1` – Positive

### Dataset Summary

| Characteristic | Value |
|---|---:|
| Total records | 3,000 |
| Amazon reviews | 1,000 |
| IMDb reviews | 1,000 |
| Yelp reviews | 1,000 |
| Positive reviews | 1,500 |
| Negative reviews | 1,500 |
| Total columns | 2 |

The dataset contains equal numbers of positive and negative reviews, providing a balanced class distribution.

## 5. Methodology and Implementation

### 5.1 Dataset Loading and Exploration

The three dataset files were loaded using Pandas and combined into a single DataFrame. Initial exploration examined dataset dimensions, column information, sentiment distribution and individual review samples.

**Observation:** Each source contributed 1,000 reviews, resulting in 3,000 records with an equal distribution of positive and negative labels.

### 5.2 Text Preprocessing

A custom preprocessing function was implemented using Python's regular expression library.

The following operations were performed:

1. Converted text into lowercase.
2. Removed punctuation and unnecessary characters.
3. Removed repeated whitespace.
4. Created a separate `clean_text` column.
5. Preserved the original review text for comparison.

**Observation:** Preprocessing standardised the review text. However, punctuation removal could produce incomplete tokens from contractions, such as `t` and `s`.

### 5.3 Text Exploration and Word Frequency

Positive and negative review examples were examined to identify differences in customer language.

Python's `Counter` class was used to calculate word frequencies. Additional analysis used Scikit-learn's `ENGLISH_STOP_WORDS` to remove common English stop words.

**Observation:** Words such as `good`, `great`, `best` and `love` appeared frequently in positive expressions. Removing common stop words helped reveal more meaningful vocabulary. However, word frequency alone cannot determine sentiment because words depend on context.

### 5.4 Dataset Splitting

The dataset was divided into training and testing subsets using an 80:20 ratio.

| Dataset | Records |
|---|---:|
| Training set | 2,400 |
| Testing set | 600 |
| Total | 3,000 |

**Configuration:**

- Training ratio: 80%
- Testing ratio: 20%
- Random state: 42
- Stratification: Enabled

Stratified splitting maintained the original sentiment class proportions in both subsets.

### 5.5 Bag of Words Representation

The `CountVectorizer` class from Scikit-learn was used to convert preprocessed reviews into numerical feature vectors.

| Feature | Result |
|---|---:|
| Training feature matrix | 2,400 × 4,560 |
| Testing feature matrix | 600 × 4,560 |
| Vocabulary size | 4,560 |

**Observation:** The textual reviews were successfully transformed into numerical representations. However, Bag of Words considers word occurrence and does not capture word order or contextual meaning.

### 5.6 Logistic Regression Training

A Logistic Regression classifier was trained using the Bag of Words training features and corresponding sentiment labels.

The model was configured with `max_iter=1000` and fitted using the training dataset.

The trained model and vectorizer were saved using Joblib for later reuse.

### 5.7 Model Evaluation

The model was evaluated using the testing dataset.

The following metrics were calculated:

- Accuracy
- Precision
- Recall
- F1-score

A classification report and confusion matrix were also generated to examine prediction performance.

### 5.8 New Sentence Predictions

The trained model was tested using five new review sentences that were not included in the original training and testing datasets.

**Observed results:**

- Positive predictions: 3
- Negative predictions: 2
- All five predictions matched their expected sentiment labels.

These examples demonstrate the model's ability to classify the selected sentences, although five examples are not sufficient to establish generalisation performance across a wider collection of unseen reviews.

## 6. Implementation Pipeline

The project follows this workflow:

```text
UCI Sentiment Dataset
        |
        v
Load Amazon, IMDb and Yelp Data
        |
        v
Combine and Explore Dataset
        |
        v
Text Preprocessing
        |
        v
Word Frequency Analysis
        |
        v
Train-Test Split (80:20)
        |
        v
Bag of Words (CountVectorizer)
        |
        v
Logistic Regression Training
        |
        v
Model Evaluation
        |
        v
New Sentence Predictions
        |
        v
Save Model and Vectorizer
```

## 7. Results and Performance Analysis

The Logistic Regression model achieved the following results on the testing dataset:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 82.33% |
| Precision | 80.89% |
| Recall | 84.67% |
| F1-score | 82.74% |

### Performance Interpretation

- **Accuracy (82.33%):** The model correctly classified approximately 82.33% of the testing reviews.
- **Precision (80.89%):** Approximately 80.89% of reviews predicted as positive were actually positive.
- **Recall (84.67%):** The model identified approximately 84.67% of the actual positive reviews.
- **F1-score (82.74%):** Indicates the balance between precision and recall.

The recall value was higher than precision, showing that the model identified a relatively high proportion of actual positive reviews, although some predicted positive reviews were incorrect.

Overall, the results demonstrate that Logistic Regression combined with Bag of Words provides a useful baseline for sentiment classification.

## 8. Screenshots and Evidence

The `screenshots/` folder contains the complete visual evidence from the practical. The following selected screenshots highlight the main implementation stages and results.

### 8.1 Sentiment Distribution

![Sentiment Distribution](screenshots/Screenshot_03_Sentiment_Distribution.png)

**Evaluation:** The visualisation confirms the balanced distribution of positive and negative reviews, with 1,500 records in each class. This provides a useful overview of the dataset before model training.

### 8.2 Text Preprocessing

![Cleaned Text](screenshots/Screenshot_07_Cleaned_Text.png)

**Evaluation:** The comparison demonstrates how lowercase conversion and character removal standardise the original reviews. It also highlights the importance of handling contractions carefully during preprocessing.

### 8.3 Bag of Words Features

![Bag of Words Features](screenshots/Screenshot_15_BoW_Features.png)

**Evaluation:** The feature representation demonstrates how text is transformed into numerical data suitable for machine learning. The vocabulary contains 4,560 features learned from the training data.

### 8.4 Model Training

![Model Training](screenshots/Screenshot_17_Model_Training.png)

**Evaluation:** The Logistic Regression classifier was successfully trained using the Bag of Words training matrix and sentiment labels.

### 8.5 Evaluation Metrics

![Evaluation Metrics](screenshots/Screenshot_20_Evaluation_Metrics.png)

**Evaluation:** The classification metrics show that the model achieved 82.33% accuracy and an F1-score of 82.74%. The results provide an overall assessment of its performance on unseen test records.

### 8.6 Confusion Matrix

![Confusion Matrix](screenshots/Screenshot_21_Confusion_Matrix.png)

**Evaluation:** The confusion matrix presents the relationship between actual and predicted sentiment classes. It helps identify correct classifications and the types of errors made by the model.

### 8.7 New Sentence Predictions

![New Sentence Predictions](screenshots/Screenshot_22_New_Sentence_Predictions.png)

**Evaluation:** The predictions demonstrate successful classification of the five selected new review sentences. Further testing with a larger independent collection would be needed for a stronger assessment of generalisation.

## 9. Model Configuration and Saved Artefacts

### Model Configuration

| Component | Configuration |
|---|---|
| Feature extraction | CountVectorizer |
| Classification algorithm | Logistic Regression |
| Maximum iterations | 1,000 |
| Training split | 80% |
| Testing split | 20% |
| Random state | 42 |
| Stratification | Enabled |

### Saved Artefacts

| Artefact | Purpose |
|---|---|
| `logistic_regression_model.pkl` | Stores the trained Logistic Regression classifier for reuse. |
| `bow_vectorizer.pkl` | Stores the fitted Bag of Words vocabulary and transformation settings. |

Both artefacts are required to transform new text using the original vocabulary and generate sentiment predictions consistently.

## 10. Project Structure and File Descriptions

```text
Lab-01-Machine-Learning/
│
├── dataset/
│   └── sentiment labelled sentences/
│       ├── amazon_cells_labelled.txt
│       ├── imdb_labelled.txt
│       └── yelp_labelled.txt
│
├── notebooks/
│   └── sentiment_analysis.ipynb
│
├── results/
│   ├── bow_vectorizer.pkl
│   └── logistic_regression_model.pkl
│
├── screenshots/
│   ├── Screenshot_01_Dataset_Loading.png
│   ├── Screenshot_02_Dataset_Information.png
│   ├── ...
│   └── Screenshot_22_New_Sentence_Predictions.png
│
└── README.md
```

### File Descriptions

| File / Folder | Description |
|---|---|
| `dataset/` | Contains the downloaded and extracted UCI sentiment-labelled review datasets used in the practical. |
| `amazon_cells_labelled.txt` | Contains Amazon customer reviews with their corresponding sentiment labels. |
| `imdb_labelled.txt` | Contains IMDb movie reviews labelled as positive or negative. |
| `yelp_labelled.txt` | Contains Yelp customer reviews and their sentiment labels. |
| `notebooks/sentiment_analysis.ipynb` | Main Jupyter Notebook containing dataset exploration, preprocessing, feature extraction, model training, evaluation and new sentence predictions. |
| `results/logistic_regression_model.pkl` | Saved trained Logistic Regression model used for future sentiment predictions. |
| `results/bow_vectorizer.pkl` | Saved CountVectorizer required to transform new review text into the same feature representation. |
| `screenshots/` | Contains 22 screenshots documenting the practical implementation, outputs, analysis and evaluation. |
| `README.md` | Provides the project overview, methodology, results, evidence, execution instructions and learning outcomes. |

## 11. How to Run the Project

### Prerequisites

- Python 3.x
- Jupyter Notebook or Visual Studio Code
- Internet connection for the initial dataset download, if the dataset ZIP file is not already available.

### Install Dependencies

Open a terminal and run:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn joblib
```

### Run the Notebook

1. Clone or download the GitHub repository.
2. Open the project folder in Visual Studio Code or Jupyter Notebook.
3. Open `notebooks/sentiment_analysis.ipynb`.
4. Ensure the `dataset/` folder is accessible relative to the notebook.
5. Execute the notebook cells sequentially from beginning to end.

The notebook automatically downloads and extracts the UCI dataset when the expected ZIP file and extracted dataset folder are not available.

### Reusing the Saved Model

The saved model and vectorizer can be loaded using Joblib:

```python
import joblib

model = joblib.load("results/logistic_regression_model.pkl")
vectorizer = joblib.load("results/bow_vectorizer.pkl")

new_reviews = ["The product is excellent and works perfectly."]

new_features = vectorizer.transform(new_reviews)
predictions = model.predict(new_features)

print(predictions)
```

The saved vectorizer must be used with the saved model to maintain the same feature representation.

## 12. Observations and Discussion

The following findings were identified throughout the practical:

- The dataset contained balanced positive and negative sentiment classes.
- Text preprocessing improved consistency by standardising the review text.
- Word frequency analysis helped identify commonly occurring vocabulary.
- Stop-word removal made the frequency analysis more informative.
- Bag of Words provided a numerical representation of textual reviews.
- Logistic Regression achieved 82.33% accuracy on the testing dataset.
- Recall was higher than precision, indicating differences in the model's classification performance.
- The five selected new sentence predictions matched their expected labels.
- The model's performance is influenced by the limitations of frequency-based text representation.

## 13. Challenges, Limitations and Improvements

| Limitation / Challenge | Possible Improvement |
|---|---|
| Bag of Words does not capture word order or contextual meaning. | Explore TF-IDF and more advanced text representations. |
| Punctuation removal can produce incomplete tokens from contractions. | Improve tokenisation and contraction handling. |
| Common words can dominate frequency analysis. | Apply more comprehensive text normalisation and stop-word handling. |
| Evaluation used one train-test split. | Perform cross-validation for more reliable evaluation. |
| Only five new sentences were used for additional testing. | Evaluate using a larger independent test collection. |

These improvements could help investigate whether alternative preprocessing and feature extraction techniques provide better classification performance.

## 14. Contributions

This section documents the practical work completed, including dataset preparation, text preprocessing, feature extraction, model development, performance evaluation, result interpretation and project documentation.

## 15. Learning Outcomes

Through this practical session, I gained experience in:

- Understanding fundamental NLP concepts.
- Loading and exploring labelled text datasets using Pandas.
- Applying text preprocessing techniques.
- Performing word frequency and stop-word analysis.
- Splitting datasets into training and testing subsets.
- Transforming text into numerical features using CountVectorizer.
- Training a Logistic Regression classification model.
- Evaluating a classifier using standard performance metrics.
- Saving and reusing trained machine learning artefacts.
- Applying sentiment classification to new text inputs.

## 16. Conclusion

This practical successfully demonstrated the application of traditional machine learning techniques for sentiment classification. The implementation covered dataset exploration, text preprocessing, word frequency analysis, Bag of Words feature extraction and Logistic Regression model training.

The trained model achieved 82.33% accuracy and an F1-score of 82.74% on the testing dataset. The practical also highlighted the importance of preprocessing, feature representation and performance evaluation in NLP applications.

Overall, this laboratory session provided a foundation for understanding how textual data can be transformed into numerical features and used to develop machine learning models for sentiment analysis.

## 17. References

1. UCI Machine Learning Repository. [Sentiment Labelled Sentences Dataset](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences).
2. Scikit-learn Documentation. [CountVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.CountVectorizer.html).
3. Scikit-learn Documentation. [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html).
4. Scikit-learn Documentation. [Model Evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html).
5. Joblib Documentation. [Persistence](https://joblib.readthedocs.io/en/latest/persistence.html).
