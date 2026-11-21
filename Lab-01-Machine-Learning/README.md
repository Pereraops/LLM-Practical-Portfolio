# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Lab Title:** Sentiment Analysis Using Traditional Machine Learning  
**Topic:** Text Preprocessing, Bag of Words and Machine Learning  
**Programming Language:** Python

## 2. Objective

The objective of this practical session was to practise basic Natural Language Processing (NLP) tasks by preprocessing text data, exploring sentiment-labelled reviews, converting text into numerical representations using Bag of Words, and training a traditional machine learning model for sentiment classification.

## 3. Dataset

The practical used the UCI Sentiment Labelled Sentences dataset.

**Dataset source:** https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences

The dataset contains reviews from three sources:

- Amazon
- IMDb
- Yelp

**Dataset summary:**
- Total records: 3,000
- Positive reviews: 1,500
- Negative reviews: 1,500

## 4. Tasks and Implementation

### Task 1 – Download and Load the Dataset

Downloaded and extracted the UCI Sentiment Labelled Sentences dataset. Loaded the three text files using Pandas and combined them into a single DataFrame.

### Task 2 – Text Preprocessing

Performed basic text preprocessing:

- Converted text into lowercase.
- Removed unnecessary characters and punctuation.
- Removed extra whitespace.
- Created a new `clean_text` column.
- Compared original and preprocessed text.

### Task 3 – Explore the Text Data

Explored positive and negative reviews and identified frequently occurring words.

Observations included:
- Positive reviews frequently contained words such as `great` and `good`.
- Negative reviews included words such as `not`.
- Common English words appeared frequently in both sentiment categories.
- Some tokens, such as `t` and `s`, appeared due to punctuation removal from contractions.

### Task 4 – Split the Dataset

Split the dataset into training and testing sets using an 80:20 ratio.

- Training records: 2,400
- Testing records: 600
- Random state: 42
- Stratified splitting was used to maintain class proportions.

### Task 5 – Create Bag of Words Representation

Used Scikit-learn's `CountVectorizer` to convert preprocessed text into numerical feature representations.

**Results:**
- Training matrix: (2400, 4560)
- Testing matrix: (600, 4560)
- Vocabulary size: 4,560 features

### Task 6 – Train a Machine Learning Model

Implemented Logistic Regression using Scikit-learn.

The model was trained using the Bag of Words training features and corresponding sentiment labels.

The trained model was saved as `logistic_regression_model.pkl` using Joblib.

### Task 7 – Evaluate Model Performance

Evaluated the model using the testing dataset.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 82.33% |
| Precision | 80.89% |
| Recall | 84.67% |
| F1-Score | 82.74% |

### Task 8 – Test with New Sentences

Tested the trained model using five new review sentences that were not part of the original dataset.

**Results:**
- Positive predictions: 3
- Negative predictions: 2
- All five predictions matched the expected sentiment of the test sentences.

## 5. Results and Evidence

The practical successfully demonstrated the use of traditional machine learning techniques for sentiment classification.

Evidence includes:
- Dataset loading and exploration outputs.
- Text preprocessing results.
- Word frequency analysis.
- Training and testing dataset split.
- Bag of Words feature representation.
- Logistic Regression training output.
- Model evaluation metrics.
- Predictions for new review sentences.

Screenshots are maintained in the `screenshots/` directory, and the implementation is available in the Jupyter Notebook.

## 6. Observations

- Text preprocessing helped standardize the review data before model training.
- Bag of Words converted textual reviews into numerical features suitable for machine learning.
- The Logistic Regression model achieved 82.33% accuracy.
- Recall (84.67%) was higher than precision (80.89%), indicating that the model identified a relatively high proportion of actual positive reviews.
- Testing with new sentences demonstrated the model's ability to classify previously unseen text.
- Bag of Words represents word frequency but does not capture the meaning or context of words.

## 7. Learning Outcomes

Through this practical session, I gained experience in:

- Understanding basic NLP preprocessing techniques.
- Loading and exploring a labelled text dataset using Pandas.
- Identifying frequently occurring words in text data.
- Splitting datasets into training and testing sets.
- Converting text into numerical features using CountVectorizer.
- Training a Logistic Regression classification model.
- Evaluating classification performance using Accuracy, Precision, Recall and F1-score.
- Saving and using a trained machine learning model.
- Applying sentiment classification to new text inputs.

## 8. Technologies and Libraries

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- NLTK
- Joblib

