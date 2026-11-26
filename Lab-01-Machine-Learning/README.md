# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## Table of Contents

1. [Laboratory Session](#1-laboratory-session)
2. [Introduction](#2-introduction)
3. [Objectives](#3-objectives)
4. [Dataset Overview](#4-dataset-overview)
5. [Methodology and Implementation](#5-methodology-and-implementation)
   - 5.1 Dataset Loading and Exploration
   - 5.2 Text Preprocessing
   - 5.3 Text Exploration and Word Frequency Analysis
   - 5.4 Dataset Splitting
   - 5.5 Bag of Words Representation
   - 5.6 Logistic Regression Model Training
   - 5.7 Model Evaluation
   - 5.8 Testing with New Sentences
6. [Results and Performance Analysis](#6-results-and-performance-analysis)
7. [Observations and Discussion](#7-observations-and-discussion)
8. [Limitations and Possible Improvements](#8-limitations-and-possible-improvements)
9. [Learning Outcomes](#9-learning-outcomes)
10. [Technologies and Libraries](#10-technologies-and-libraries)
11. [Repository Structure](#11-repository-structure)
12. [How to Run the Project](#12-how-to-run-the-project)
13. [Conclusion](#13-conclusion)

---

## 1. Laboratory Session

- **Module:** PUSL3205 – Large Language Models and Generative AI
- **Laboratory:** Lab 01
- **Title:** Sentiment Analysis Using Traditional Machine Learning
- **Topic:** Text Preprocessing, Bag of Words and Machine Learning
- **Programming Language:** Python

## 2. Introduction

Sentiment analysis is a Natural Language Processing (NLP) technique used to identify the emotional polarity expressed in textual data. It is commonly applied to customer reviews, product feedback and online opinions to understand whether a statement expresses a positive or negative sentiment.

This practical explores the implementation of a traditional machine learning approach to sentiment classification. It involves preprocessing text data, exploring sentiment-labelled reviews, transforming textual information into numerical features using the Bag of Words technique, and training a Logistic Regression classifier.

## 3. Objectives

The main objectives of this practical were to:

- Understand basic Natural Language Processing concepts.
- Load and explore a sentiment-labelled text dataset.
- Apply text preprocessing techniques to improve text consistency.
- Explore positive and negative reviews and identify frequently occurring words.
- Convert textual data into numerical representations using Bag of Words.
- Train a traditional machine learning classification model.
- Evaluate model performance using standard classification metrics.
- Apply the trained model to classify new review sentences.

## 4. Dataset Overview

The practical uses the **UCI Sentiment Labelled Sentences Dataset**.

**Dataset source:** [UCI Machine Learning Repository – Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)

The dataset contains customer reviews collected from three sources:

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

The dataset contains an equal number of positive and negative reviews, resulting in a balanced class distribution.

## 5. Methodology and Implementation

### 5.1 Dataset Loading and Exploration

The three dataset files were loaded using Pandas and combined into a single DataFrame.

Initial exploration was performed to examine:

- Dataset dimensions and column information.
- The number of records from each source.
- The distribution of positive and negative sentiment labels.
- Sample records from the combined dataset.

**Observation:**

All three sources contained 1,000 reviews each, resulting in 3,000 records. The dataset contained 1,500 positive and 1,500 negative reviews, confirming an equal class distribution.

### 5.2 Text Preprocessing

A preprocessing function was implemented to standardise the review text before feature extraction.

The following operations were performed:

1. Converted text into lowercase.
2. Removed punctuation and unnecessary characters.
3. Eliminated extra whitespace.
4. Created a separate `clean_text` column.
5. Preserved the original review text for comparison.

**Observation:**

The preprocessing process standardised the review text and reduced unnecessary characters. However, punctuation removal caused some contractions to produce incomplete tokens, such as `t` and `s`. This highlights a limitation of the current preprocessing approach.

### 5.3 Text Exploration and Word Frequency Analysis

Positive and negative review examples were examined to identify differences in the language used by customers.

Word frequency analysis was performed using Python's `Counter` class. An additional analysis excluded common English stop words using Scikit-learn's `ENGLISH_STOP_WORDS`.

**Observation:**

Words such as `good`, `great`, `best` and `love` appeared frequently and were associated with positive expressions, while `bad` appeared in negative feedback. Product-related words such as `phone`, `movie` and `food` reflected the different review domains.

Removing common stop words helped reveal more meaningful vocabulary. However, word frequency alone cannot determine sentiment because the meaning of a word depends on its context.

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

Stratified splitting was used to maintain the original class proportions in both subsets.

**Observation:**

The split provided separate datasets for model training and evaluation while maintaining the distribution of positive and negative sentiment labels.

### 5.5 Bag of Words Representation

The `CountVectorizer` class from Scikit-learn was used to transform preprocessed reviews into numerical feature vectors.

The Bag of Words technique represents each review based on the occurrence of words in the vocabulary.

**Results:**

| Feature | Shape / Value |
|---|---:|
| Training feature matrix | (2400, 4560) |
| Testing feature matrix | (600, 4560) |
| Vocabulary size | 4,560 |

**Observation:**

The textual reviews were successfully converted into numerical representations suitable for machine learning. However, Bag of Words considers word occurrence and does not capture word order or contextual meaning.

### 5.6 Logistic Regression Model Training

A Logistic Regression classifier from Scikit-learn was trained using the Bag of Words training features and their corresponding sentiment labels.

The trained model was saved using Joblib for later use.

**Saved model:** `logistic_regression_model.pkl`

### 5.7 Model Evaluation

The trained model was evaluated using the testing dataset.

The following classification metrics were calculated:

- Accuracy
- Precision
- Recall
- F1-score

A classification report and confusion matrix were also used to examine prediction performance.

### 5.8 Testing with New Sentences

The trained model was tested using five new review sentences that were not included in the original training and testing datasets.

The model generated sentiment predictions for each sentence.

**Results:**

- Positive predictions: 3
- Negative predictions: 2
- All five predictions matched their expected sentiment labels.

**Observation:**

The predictions demonstrated that the trained model could classify the selected new sentences. However, five test examples are insufficient to establish the model's generalisation performance across a wider range of unseen reviews.

## 6. Results and Performance Analysis

The Logistic Regression model achieved the following performance on the testing dataset:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 82.33% |
| Precision | 80.89% |
| Recall | 84.67% |
| F1-score | 82.74% |

### Performance Interpretation

- **Accuracy (82.33%):** The model correctly classified approximately 82.33% of the testing reviews.
- **Precision (80.89%):** Approximately 80.89% of the reviews predicted as positive were actually positive.
- **Recall (84.67%):** The model identified approximately 84.67% of the actual positive reviews.
- **F1-score (82.74%):** The F1-score represents the balance between precision and recall.

The recall value was higher than precision, indicating that the model identified a relatively high proportion of actual positive reviews, although some predicted positive reviews were incorrect.

Overall, the results demonstrate that Logistic Regression with Bag of Words can provide a useful baseline for sentiment classification.

## 7. Observations and Discussion

The following findings were identified throughout the practical:

- The dataset contained balanced positive and negative sentiment classes.
- Text preprocessing improved consistency by converting reviews into lowercase and removing unnecessary characters.
- Word frequency analysis helped identify commonly occurring vocabulary and potential sentiment-related patterns.
- Stop-word removal made the frequency analysis more informative.
- Bag of Words provided a numerical representation of textual reviews.
- Logistic Regression achieved an accuracy of 82.33% on the testing dataset.
- The model achieved a recall of 84.67%, which was higher than its precision of 80.89%.
- Testing with five new sentences demonstrated successful predictions for those selected examples.
- The model's performance is influenced by the limitations of frequency-based text representation.

## 8. Limitations and Possible Improvements

Although the practical successfully demonstrated traditional machine learning-based sentiment classification, several limitations were identified.

| Limitation | Possible Improvement |
|---|---|
| Bag of Words does not capture contextual meaning or word order. | Explore TF-IDF and more advanced text representations. |
| Punctuation removal can produce incomplete tokens from contractions. | Improve tokenisation and contraction handling. |
| Common words can dominate frequency analysis. | Apply more comprehensive text normalisation and stop-word handling. |
| Evaluation was performed using one train-test split. | Perform cross-validation for more reliable evaluation. |
| Only five new sentences were used for additional testing. | Evaluate the model using a larger independent test collection. |

These improvements could help investigate whether alternative preprocessing and feature extraction methods provide better classification performance.

## 9. Learning Outcomes

Through this practical session, I gained practical experience in:

- Understanding fundamental NLP concepts.
- Loading and exploring labelled text datasets using Pandas.
- Applying basic text preprocessing techniques.
- Comparing positive and negative customer reviews.
- Performing word frequency and stop-word analysis.
- Splitting datasets into training and testing subsets.
- Transforming text into numerical features using CountVectorizer.
- Training a Logistic Regression classification model.
- Evaluating a classifier using standard performance metrics.
- Saving and reusing a trained machine learning model.
- Applying sentiment classification to new text inputs.

## 10. Technologies and Libraries

The practical was implemented using the following technologies and libraries:

| Technology / Library | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Text vectorisation, model training and evaluation |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Joblib | Saving the trained model |

## 11. Repository Structure

```text
Lab-01-Sentiment-Analysis/
│
├── README.md
│
├── notebooks/
│   └── sentiment_analysis.ipynb
│
├── Screenshots/
│   ├── Screenshot_01_Dataset_Loading.png
│   ├── Screenshot_02_Dataset_Information.png
│   └── ...
│
└── models/
    └── logistic_regression_model.pkl
```

*Note: The structure above is the recommended organisation. Adjust filenames and folders to match the actual repository.*

## 12. How to Run the Project

### Prerequisites

- Python 3.x
- Jupyter Notebook or Visual Studio Code

### Install Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn joblib
```

### Run the Notebook

1. Clone or download the repository.
2. Open the project in Jupyter Notebook or Visual Studio Code.
3. Ensure the dataset files are available in the expected dataset directory.
4. Open `sentiment_analysis.ipynb`.
5. Execute the notebook cells sequentially from beginning to end.

## 13. Conclusion

This practical successfully demonstrated the application of traditional machine learning techniques for sentiment classification. The process included dataset exploration, text preprocessing, word frequency analysis, Bag of Words feature extraction and Logistic Regression model training.

The trained model achieved 82.33% accuracy, with an F1-score of 82.74% on the testing dataset. The practical also highlighted the importance of preprocessing, feature representation and performance evaluation in NLP applications.

Overall, this laboratory session provided a foundation for understanding how textual data can be transformed into numerical features and used to develop machine learning models for sentiment analysis.
