# Lab 03 – Developing a Tiny Transformer Language Model

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Practical Topic:** Developing a Tiny Transformer Language Model  
**Dataset:** TinyStories – Hugging Face  
**Framework:** PyTorch  
**Programming Language:** Python

---

## 1. Introduction

This laboratory practical involved developing a small Transformer-based language model capable of generating story-like text. The implementation used the TinyStories dataset, which contains short stories written in simple English.

The main purpose was to understand how a Transformer language model processes text, learns relationships between tokens, predicts the next token, and generates new text based on a given prompt.

A character-level tokenization approach was used to simplify the vocabulary and demonstrate the fundamental mechanisms of language modelling. The model was implemented using PyTorch, trained on a selected subset of the dataset, evaluated using training loss, validation loss and perplexity, and tested through story generation.

## 2. Objectives

The main objectives of this practical were to:

- Explore and understand the TinyStories dataset.
- Perform text preprocessing and character-level tokenization.
- Prepare input and target sequences for next-token prediction.
- Understand and implement the main components of a Transformer architecture.
- Train a language model using cross-entropy loss and backpropagation.
- Monitor training and validation performance.
- Evaluate the model using validation loss and perplexity.
- Generate text using a trained Transformer model.
- Investigate the effect of training settings on model performance.
- Save and reload the trained model and its configuration.

## 3. Tools and Technologies

| Tool / Library | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Building and training the Transformer |
| Hugging Face Datasets | Loading the TinyStories dataset |
| Pandas | Exploring dataset information |
| Matplotlib | Visualising training and validation loss |
| JSON | Storing model configuration |

## 4. Dataset Exploration and Preparation

### 4.1 Loading the Dataset

The TinyStories dataset was loaded from Hugging Face using the `roneneldan/TinyStories` dataset repository.

The dataset contains two splits:

| Dataset Split | Number of Stories |
|---|---:|
| Training | 2,119,719 |
| Validation | 21,990 |
| **Total** | **2,141,709** |

Several sample stories were displayed to understand their content and structure.

The word counts of the first 1,000 stories were also examined.

| Measurement | Result |
|---|---:|
| Average story length | 183.80 words |
| Shortest story | 61 words |
| Longest story | 837 words |

**Interpretation:**

The exploration showed that the dataset contains stories of different lengths, although the selected samples were generally short. This made TinyStories suitable for experimenting with a small language model and understanding text-generation concepts.

### 4.2 Text Preprocessing and Character-Level Tokenization

A subset of 10,000 training stories was selected to reduce the amount of data used during model development.

The selected stories were combined into a single text corpus. A character-level vocabulary was then created by identifying all unique characters in the corpus.

The preprocessing results were:

| Measurement | Result |
|---|---:|
| Selected stories | 10,000 |
| Total characters | 8,674,761 |
| Average characters per story | 867.48 |
| Vocabulary size | 92 |

Two dictionaries were created:

- `stoi`: Maps each character to an integer.
- `itos`: Maps each integer back to its corresponding character.

Encoding and decoding were tested using a sample sentence. The successful reconstruction confirmed that the character mappings worked correctly.

**Interpretation:**

Character-level tokenization produced a relatively small vocabulary of 92 unique characters. This simplified the model's prediction task because it only needed to predict characters rather than complete words. However, character-level models generally require more prediction steps to generate meaningful words and sentences.

### 4.3 Preparing Training Data

The encoded text was converted into input and target sequences for next-character prediction.

The following settings were used:

| Parameter | Value |
|---|---:|
| Block size | 128 |
| Batch size | 4 |
| Input sequence shape | (4, 128) |
| Target sequence shape | (4, 128) |

The target sequence was created by shifting the input sequence one character forward.

For example, the model receives a sequence of characters and learns to predict the character that follows each position.

**Interpretation:**

This process prepared the dataset for supervised next-token prediction. The model learns by comparing its predicted characters with the actual next characters in the target sequence.

## 5. Transformer Model Architecture

A small Transformer language model was implemented using PyTorch.

The architecture included:

- **Token embeddings:** Convert character IDs into numerical vector representations.
- **Positional embeddings:** Provide information about the position of each character in a sequence.
- **Masked multi-head self-attention:** Allow the model to learn relationships between characters while preventing access to future positions.
- **Feed-forward neural networks:** Process the representations produced by the attention mechanism.
- **Residual connections:** Help preserve information and support gradient flow through the network.
- **Layer normalization:** Help stabilise the training process.
- **Language model head:** Produces prediction scores for the next character in the vocabulary.

### Model Configuration

| Parameter | Configuration |
|---|---:|
| Vocabulary size | 92 |
| Embedding dimension | 128 |
| Number of attention heads | 4 |
| Number of Transformer layers | 2 |
| Block size | 128 |
| Dropout | 0.1 |
| Learning rate | 0.001 |
| Optimizer | AdamW |
| Loss function | Cross-Entropy Loss |

The model was tested using a sample batch. Its output logits had the shape `(4, 128, 92)`, representing predictions for 92 possible characters at each of the 128 sequence positions across four samples.

**Interpretation:**

The successful output shape confirmed that the model could process the input sequences and produce next-character prediction scores with the expected dimensions.

## 6. Model Initialization and Training

The model was initialized using PyTorch. Cross-entropy loss was selected to measure the difference between the predicted character distributions and the actual target characters.

The AdamW optimizer was used to update model parameters through backpropagation.

The initial training experiment used 500 iterations.

During training, the following process was repeated:

1. Obtain a batch of input and target sequences.
2. Pass the input through the Transformer.
3. Generate next-character predictions.
4. Calculate cross-entropy loss.
5. Perform backpropagation.
6. Update the model parameters using the optimizer.

Training and validation losses were recorded at regular intervals.

### Training Results

| Iteration | Training Loss | Validation Loss |
|---:|---:|---:|
| 0 | 3.8599 | 3.8541 |
| 100 | 2.4504 | 2.4582 |
| 200 | 2.3696 | 2.3716 |
| 300 | 2.3558 | 2.3732 |
| 400 | 2.2845 | 2.2988 |

**Interpretation:**

Both training and validation losses decreased considerably during the training process.

The initial loss values were approximately 3.85, while the recorded values at iteration 400 were approximately 2.28 for training and 2.30 for validation.

This indicates that the model gradually learned patterns from the training data and improved its next-character prediction ability.

The training and validation losses remained relatively close to each other, suggesting that there was no large observed gap between the two measurements during this experiment.

## 7. Training Performance Visualisation

Training and validation losses were plotted using Matplotlib.

The graph demonstrated a general downward trend in both curves.

**Interpretation:**

The decreasing loss curves indicate that the model was learning from the dataset. The relatively small difference between training and validation loss suggests that the model's performance on the validation samples was similar to its performance on the training samples.

However, the graph alone does not establish that the model can generate grammatically correct or meaningful stories. Text generation was therefore examined separately.

## 8. Model Evaluation

The trained model was evaluated using training loss, validation loss and perplexity.

The evaluation results after the initial 500-iteration experiment were:

| Evaluation Metric | Result |
|---|---:|
| Training Loss | 2.2494 |
| Validation Loss | 2.2511 |
| Perplexity | 9.4979 |

Perplexity was calculated using the exponential of validation loss:

`Perplexity = exp(Validation Loss)`

**Interpretation:**

The training and validation losses were very close, indicating similar prediction performance on the sampled training and validation batches.

The perplexity value of approximately 9.50 represents the model's uncertainty when predicting the next character. A lower perplexity generally indicates better next-token prediction performance when comparing models evaluated under the same conditions.

## 9. Story Generation

A text-generation function was implemented to generate new text from a starting prompt.

The prompt used for testing was:

`Once upon a time`

The model generated story-like text by repeatedly predicting the next character and sampling from the predicted probability distribution.

### Generated Output – 500 Iterations

The generated output contained some recognisable words and story-like structures. However, it also contained incomplete words, spelling errors and grammatically incorrect sentences.

**Interpretation:**

The generated output demonstrated that the model had learned some basic character patterns from the dataset. Nevertheless, the text was not consistently meaningful. This suggests that the initial training was insufficient for learning stronger language patterns and producing coherent stories.

## 10. Experiment: Increasing Training Iterations

To investigate the effect of additional training, the original 500-iteration model was saved and training was continued for another 1,000 iterations.

This resulted in a total of 1,500 training iterations.

The Transformer architecture and other model settings were kept unchanged during this experiment.

### Comparison of Evaluation Results

| Metric | 500 Iterations | 1,500 Iterations |
|---|---:|---:|
| Training Loss | 2.2494 | 1.7815 |
| Validation Loss | 2.2511 | 1.7648 |
| Perplexity | 9.4979 | 5.8404 |

### Interpretation of Experimental Outcomes

The results show that increasing the training iterations improved the model's prediction performance.

- Training loss decreased from 2.2494 to 1.7815.
- Validation loss decreased from 2.2511 to 1.7648.
- Perplexity decreased from 9.4979 to 5.8404.

The validation loss decreased by approximately 21.6%, while perplexity decreased by approximately 38.5%.

These improvements indicate that the model became better at predicting the next character after additional training.

The generated output after 1,500 iterations also contained more recognisable word patterns compared with the initial output. However, the generated stories still contained grammatical errors and incoherent sentences.

**Overall finding:** Additional training improved next-character prediction performance, but a lower loss and perplexity did not automatically result in fully meaningful story generation.

*Experimental limitation: This experiment changed the number of training iterations while keeping the architecture unchanged. A separate comparison changing the number of Transformer layers, attention heads, or training epochs is still required to fully address the model-settings experiment in the laboratory instructions.*

## 11. Saving and Reloading the Model

The trained model parameters and configuration were saved for future use.

The following files were created:

| File | Description |
|---|---|
| `tiny_transformer_500_iters.pth` | Model checkpoint after 500 iterations |
| `tiny_transformer_1500_iters.pth` | Model checkpoint after 1,500 iterations |
| `tiny_transformer_config.json` | Model architecture and training configuration |

The saved model was loaded successfully using PyTorch. Text generation was tested again using the loaded model.

**Interpretation:**

Successful model loading confirmed that the model parameters had been saved and could be restored for future use without repeating the entire training process.

## 12. Mechanisms Used to Improve Model Performance

Several mechanisms were incorporated into the Transformer architecture and training process.

| Mechanism | Purpose |
|---|---|
| Positional Embeddings | Provide sequence-position information. |
| Masked Self-Attention | Prevent access to future characters during prediction. |
| Multi-Head Attention | Learn different relationships between characters. |
| Residual Connections | Support information and gradient flow. |
| Layer Normalization | Improve training stability. |
| Dropout | Help reduce overfitting. |
| AdamW Optimizer | Update model parameters during training. |
| Validation Monitoring | Observe performance on validation data. |

Increasing the number of training iterations also improved the measured prediction performance in the experiment.

## 13. Overall Discussion and Learning Outcomes

This practical provided hands-on experience in implementing and training a small Transformer language model.

The experiment demonstrated how raw text can be converted into numerical sequences, processed using token and positional embeddings, and passed through masked self-attention and feed-forward layers to predict the next character.

The evaluation results showed that increasing training iterations improved both validation loss and perplexity. However, the generated stories demonstrated an important limitation: good numerical evaluation results do not necessarily guarantee fluent and coherent text generation.

The use of a small dataset subset, character-level tokenization and a relatively small Transformer architecture also limited the model's ability to learn complex language patterns.

Through this practical, the following skills and concepts were developed:

- Dataset loading and exploration using Hugging Face.
- Character-level text preprocessing and tokenization.
- Preparing input and target sequences for language modelling.
- Implementing Transformer architecture components using PyTorch.
- Understanding masked self-attention and positional embeddings.
- Training a language model using backpropagation.
- Monitoring and interpreting training and validation loss.
- Evaluating language models using perplexity.
- Generating text from a trained model.
- Saving and restoring model checkpoints.

## 14. Project Structure

```text
Lab-03-Tiny-Transformer/
│
├── README.md
│
├── notebooks/
│   └── tiny_transformer.ipynb
│
└── results/
    ├── tiny_transformer_500_iters.pth
    ├── tiny_transformer_1500_iters.pth
    ├── tiny_transformer_config.json
    │
    └── screenshots/
        ├── 01-dataset-exploration.png
        ├── 02-tokenization.png
        ├── 03-training-data.png
        ├── 04-transformer-architecture.png
        ├── 05-training-results.png
        ├── 06-loss-curve.png
        └── 07-story-generation.png
```

## 15. References

1. Hugging Face (n.d.) *TinyStories Dataset*. Available at: https://huggingface.co/datasets/roneneldan/TinyStories
2. PyTorch (n.d.) *PyTorch Documentation*. Available at: https://pytorch.org/docs/stable/index.html


