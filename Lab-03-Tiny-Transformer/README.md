# Lab 03 – Developing a Tiny Transformer Language Model

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Laboratory:** Lab 03  
**Practical Topic:** Developing a Tiny Transformer Language Model  
**Dataset:** TinyStories – Hugging Face  
**Framework:** PyTorch  
**Programming Language:** Python  

---

## 1. Introduction

This practical focused on developing a small Transformer-based language model capable of generating story-like text. The TinyStories dataset was used to understand how language models process text, learn relationships between characters, predict the next character and generate text from a given prompt.

A character-level tokenisation approach was implemented using PyTorch. The model was trained and evaluated using training loss, validation loss and perplexity. An additional experiment investigated how increasing the training iterations affected model performance.

## 2. Objectives

The main objectives of this practical were to:

- Explore and understand the TinyStories dataset.
- Apply character-level text tokenisation.
- Prepare input and target sequences for next-character prediction.
- Understand and implement Transformer architecture components.
- Train a language model using backpropagation.
- Monitor training and validation performance.
- Evaluate the model using loss and perplexity.
- Generate stories using a trained Transformer model.
- Investigate the effect of increasing training iterations.
- Save and reload model checkpoints and configurations.

## 3. Tools and Technologies

| Tool / Library | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Building and training the Transformer model |
| Hugging Face Datasets | Loading the TinyStories dataset |
| Pandas | Dataset exploration and analysis |
| Matplotlib | Visualising training and validation loss |
| JSON | Storing model configuration |

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Objectives](#2-objectives)
- [3. Tools and Technologies](#3-tools-and-technologies)
- [4. Dataset Exploration and Preparation](#4-dataset-exploration-and-preparation)
- [5. Character-Level Tokenisation](#5-character-level-tokenisation)
- [6. Preparing Training Data](#6-preparing-training-data)
- [7. Transformer Architecture](#7-transformer-architecture)
- [8. Model Training](#8-model-training)
- [9. Training Performance Visualisation](#9-training-performance-visualisation)
- [10. Model Evaluation](#10-model-evaluation)
- [11. Story Generation](#11-story-generation)
- [12. Experiment: Increasing Training Iterations](#12-experiment-increasing-training-iterations)
- [13. Model Saving and Configuration](#13-model-saving-and-configuration)
- [14. Implementation Pipeline](#14-implementation-pipeline)
- [15. Results and Analytical Evaluation](#15-results-and-analytical-evaluation)
- [16. Screenshots and Evidence](#16-screenshots-and-evidence)
- [17. Project Structure and File Descriptions](#17-project-structure-and-file-descriptions)
- [18. How to Run the Project](#18-how-to-run-the-project)
- [19. Observations and Discussion](#19-observations-and-discussion)
- [20. Challenges, Limitations and Future Improvements](#20-challenges-limitations-and-future-improvements)
- [21. Contributions](#21-contributions)
- [22. Learning Outcomes](#22-learning-outcomes)
- [23. Conclusion](#23-conclusion)
- [24. References](#24-references)

---

## 4. Dataset Exploration and Preparation

The TinyStories dataset was loaded from Hugging Face using the `roneneldan/TinyStories` dataset repository.

The dataset contains two splits:

| Dataset Split | Number of Stories |
|---|---:|
| Training | 2,119,719 |
| Validation | 21,990 |
| **Total** | **2,141,709** |

The first 1,000 training stories were examined to understand their length and structure.

| Measurement | Result |
|---|---:|
| Stories analysed | 1,000 |
| Average word count | 183.80 |
| Shortest story | 61 words |
| Longest story | 837 words |

A subset of 10,000 training stories was selected for model development. This reduced the computational requirements while providing sufficient text for the practical experiment.

## 5. Character-Level Tokenisation

The selected stories were combined into a single text corpus. A character-level vocabulary was created by identifying the unique characters in the text.

| Measurement | Result |
|---|---:|
| Selected stories | 10,000 |
| Total characters | 8,674,761 |
| Average characters per story | 867.48 |
| Vocabulary size | 92 |

Two dictionaries were created:

- `stoi`: Converts each character into an integer ID.
- `itos`: Converts integer IDs back into their corresponding characters.

Encoding and decoding were tested using the sample sentence `Hello Lily!`. The original sentence was successfully reconstructed.

**Evaluation:** Character-level tokenisation created a relatively small vocabulary. However, the model must predict individual characters rather than complete words, requiring more prediction steps to generate meaningful text.

## 6. Preparing Training Data

The encoded text was divided into training and validation data using a 90:10 ratio.

The input and target sequences were created by shifting the sequence one character forward, allowing the model to learn next-character prediction.

| Parameter | Value |
|---|---:|
| Training data | 90% |
| Validation data | 10% |
| Block size | 128 |
| Batch size | 4 |
| Input shape | (4, 128) |
| Target shape | (4, 128) |

**Evaluation:** The input and target batches were successfully generated with matching dimensions. This prepared the text data for next-character prediction.

## 7. Transformer Architecture

A small Transformer language model was implemented using PyTorch.

The architecture included:

- **Token Embeddings:** Convert character IDs into numerical representations.
- **Positional Embeddings:** Provide information about character positions.
- **Causal Self-Attention:** Allow the model to learn relationships between previous characters without accessing future characters.
- **Feed-Forward Network:** Processes the attention representations.
- **Residual Connections:** Support information and gradient flow.
- **Layer Normalisation:** Helps stabilise training.
- **Language Model Head:** Produces prediction scores for the next character.

### Model Configuration

| Parameter | Configuration |
|---|---:|
| Vocabulary size | 92 |
| Embedding dimension | 128 |
| Attention heads | 4 |
| Transformer layers | 2 |
| Block size | 128 |
| Batch size | 4 |
| Dropout | 0.1 |
| Learning rate | 0.001 |
| Optimizer | AdamW |
| Loss function | Cross-Entropy Loss |
| Execution device | CPU |
| Total model parameters | 436,828 |

The model successfully generated output logits with the expected shape of `(4, 128, 92)`.

**Evaluation:** The output dimensions confirmed that the Transformer could process the input sequences and generate prediction scores for all 92 characters at each sequence position.

## 8. Model Training

The Transformer model was trained using PyTorch with the AdamW optimizer and Cross-Entropy Loss.

The training process included:

1. Generating input and target batches.
2. Passing the input sequences through the model.
3. Predicting the next characters.
4. Calculating the loss.
5. Performing backpropagation.
6. Updating the model parameters.

The initial experiment used 500 training iterations. Training and validation losses were recorded at regular intervals.

### Training Results

| Iteration | Training Loss | Validation Loss |
|---:|---:|---:|
| 0 | 4.1343 | 4.1255 |
| 100 | 2.4537 | 2.4312 |
| 200 | 2.3815 | 2.3702 |
| 300 | 2.3462 | 2.3598 |
| 400 | 2.2877 | 2.3066 |

**Evaluation:** Both training and validation losses decreased considerably during training. This indicates that the model gradually learned patterns from the selected text corpus.

## 9. Training Performance Visualisation

Matplotlib was used to plot the training and validation loss curves.

The graph demonstrates a general downward trend in both curves throughout the training process.

**Evaluation:** The relatively close training and validation loss curves indicate similar performance on both sampled datasets during the experiment. However, loss curves alone cannot establish whether the generated stories are grammatically correct or coherent.

## 10. Model Evaluation

The model was evaluated using training loss, validation loss and perplexity after 500 iterations.

| Evaluation Metric | Result |
|---|---:|
| Training Loss | 2.2513 |
| Validation Loss | 2.2564 |
| Perplexity | 9.5487 |

Perplexity was calculated using:

`Perplexity = exp(Validation Loss)`

**Evaluation:** The close training and validation losses indicate similar prediction performance on the sampled datasets. The perplexity value represents the model's uncertainty when predicting the next character. Lower perplexity generally indicates better prediction performance when models are evaluated under comparable conditions.

## 11. Story Generation

An autoregressive text-generation function was implemented to generate new text using the trained model.

The prompt used for testing was:

`Once upon a time`

The model repeatedly predicted the next character and sampled from the predicted probability distribution to generate story-like text.

**Evaluation:** The generated outputs contained recognisable words and basic story structures. However, incomplete words, spelling errors and grammatical inconsistencies were also observed. This indicates that the model had learned some character patterns but had not yet developed strong language-generation capabilities.

## 12. Experiment: Increasing Training Iterations

An additional experiment was conducted to investigate the effect of increasing the training iterations.

The original model was saved after 500 iterations. Training was then continued for another 1,000 iterations, resulting in 1,500 total iterations.

The Transformer architecture and other model settings were kept unchanged.

### Comparison of Evaluation Results

| Metric | 500 Iterations | 1,500 Iterations |
|---|---:|---:|
| Training Loss | 2.2513 | 1.7467 |
| Validation Loss | 2.2564 | 1.7394 |
| Perplexity | 9.5487 | 5.6941 |

### Analytical Evaluation

The results demonstrate improvements after additional training:

- Training loss decreased from 2.2513 to 1.7467.
- Validation loss decreased from 2.2564 to 1.7394.
- Perplexity decreased from 9.5487 to 5.6941.

The validation loss decreased by approximately 22.9%, while perplexity decreased by approximately 40.4%.

These results indicate that the model became better at predicting the next character after additional training.

However, improved numerical evaluation does not necessarily guarantee fully coherent story generation. The model's architecture, dataset subset and character-level tokenisation continued to limit its language-generation capabilities.

**Experimental limitation:** This experiment investigated the effect of increasing training iterations while keeping the architecture unchanged. It did not compare alternative Transformer configurations such as different numbers of layers or attention heads.

## 13. Model Saving and Configuration

The trained model checkpoints and configuration were saved for future use.

| File | Description |
|---|---|
| `tiny_transformer_500_iters.pth` | Stores the model weights after the initial 500-iteration experiment. |
| `tiny_transformer_1500_iters.pth` | Stores the model weights after 1,500 total iterations. |
| `tiny_transformer_config.json` | Stores the model architecture and training configuration. |

The saved model can be loaded using PyTorch and used for further text-generation experiments without repeating the complete training process.

## 14. Implementation Pipeline

The practical followed this workflow:

```text
TinyStories Dataset
        |
        v
Dataset Loading and Exploration
        |
        v
Select 10,000 Training Stories
        |
        v
Text Preprocessing
        |
        v
Character-Level Tokenisation
        |
        v
Encode Text into Numerical IDs
        |
        v
Prepare Training and Validation Data
        |
        v
Generate Input and Target Batches
        |
        v
Build Transformer Architecture
        |
        v
Train for 500 Iterations
        |
        v
Evaluate Loss and Perplexity
        |
        v
Generate Stories
        |
        v
Continue Training to 1,500 Iterations
        |
        v
Compare Model Performance
        |
        v
Save Model Checkpoints and Configuration
```

## 15. Results and Analytical Evaluation

The practical successfully demonstrated the development of a small character-level Transformer language model.

The most important experimental finding was the improvement in prediction performance after increasing the training iterations.

<text> </text>

| Evaluation Area | Main Finding |
|---|---|
| Dataset | A subset of 10,000 TinyStories was used. |
| Tokenisation | Character-level vocabulary contained 92 unique characters. |
| Architecture | The model contained 2 Transformer layers and 4 attention heads. |
| Initial training | Training and validation losses decreased during the 500 iterations. |
| Model evaluation | Initial perplexity was 9.5487. |
| Extended training | Perplexity improved to 5.6941 after 1,500 iterations. |
| Text generation | The model generated story-like text but still produced language errors. |

The experiment demonstrated that additional training improved next-character prediction. Nevertheless, further improvements to the dataset, model architecture and training process would be needed to generate more coherent stories.

## 16. Screenshots and Evidence

The `screenshots/` folder contains the complete visual evidence from the practical. The following selected screenshots demonstrate the main implementation stages and outcomes.

## 16. Results and Evidence

This section presents the key implementation stages and outputs of the Tiny Transformer practical. The screenshots provide visual evidence of dataset exploration, tokenisation, model architecture, training, loss monitoring and story generation.

## 16. Results and Evidence

| Section | Screenshot | Evaluation |
|---|---|---|
| **16.1 Dataset Exploration** | [View Screenshot](screenshots/01-dataset-exploration.png) | Explored the TinyStories dataset, including sample stories and text lengths. |
| **16.2 Character-Level Tokenisation** | [View Screenshot](screenshots/02-tokenization.png) | Created a 92-character vocabulary and verified successful encoding and decoding. |
| **16.3 Transformer Architecture** | [View Screenshot](screenshots/04-transformer-architecture.png) | Implemented the Transformer components using PyTorch with the selected model configuration. |
| **16.4 Training Results** | [View Screenshot](screenshots/05-training-results.png) | Both training and validation losses decreased during the initial 500 iterations. |
| **16.5 Training and Validation Loss Curve** | [View Screenshot](screenshots/06-loss-curve.png) | The loss curves show a downward trend, indicating that the model learned from the training data. |
| **16.6 Story Generation** | [View Screenshot](screenshots/07-story-generation.png) | The model generated stories from prompts, although spelling, grammar and coherence remained limited. |

*The remaining screenshots are available in the `screenshots/` folder for reference.*

## 17. Project Structure and File Descriptions

```text
Lab-03-Tiny-Transformer/
│
├── README.md
│
├── notebooks/
│   └── tiny_transformer.ipynb
│
├── results/
│   ├── tiny_transformer_500_iters.pth
│   ├── tiny_transformer_1500_iters.pth
│   └── tiny_transformer_config.json
│
└── screenshots/
    ├── 01-dataset-exploration.png
    ├── 02-tokenization.png
    ├── 03-trainning-data.png
    ├── 04-transformer-architecture.png
    ├── 05-training-results.png
    ├── 06-loss-curve.png
    └── 07-story-generation.png
```

### File Descriptions

| File / Folder | Description |
|---|---|
| `notebooks/tiny_transformer.ipynb` | Main Jupyter Notebook containing dataset exploration, character-level tokenisation, data preparation, Transformer implementation, model training, evaluation and story generation. |
| `results/tiny_transformer_500_iters.pth` | Contains the model checkpoint from the initial 500-iteration training experiment. |
| `results/tiny_transformer_1500_iters.pth` | Contains the model checkpoint after continuing training to 1,500 total iterations. |
| `results/tiny_transformer_config.json` | Stores the vocabulary size, embedding dimension, attention heads, Transformer layers, dropout, block size, batch size and training settings. |
| `screenshots/` | Contains screenshots documenting dataset exploration, tokenisation, model architecture, training, evaluation and generated stories. |
| `README.md` | Documents the practical objectives, implementation, experimental results, evidence, execution instructions and learning outcomes. |

## 18. How to Run the Project

### Prerequisites

- Python 3.x
- Jupyter Notebook or Visual Studio Code
- Internet connection for downloading the TinyStories dataset.

### Install Dependencies

Open a terminal and run:

```bash
pip install torch datasets transformers pandas matplotlib
```

## 17. How to Run the Notebook

1. Open the `Lab-03-Tiny-Transformer` folder in Visual Studio Code.
2. Open `notebooks/tiny_transformer.ipynb`.
3. Select a Python environment with the required libraries installed.
4. Run the notebook cells sequentially from beginning to end.

**Note:** The notebook downloads the TinyStories dataset from Hugging Face. An internet connection is required for the initial download.

### Load a Saved Model

The saved model checkpoints can be loaded using PyTorch. The model architecture must first be defined using the same configuration.

```python
import torch

checkpoint = torch.load(
    "results/tiny_transformer_1500_iters.pth",
    map_location="cpu"
)

model.load_state_dict(checkpoint)
model.eval()
```

## 19. Observations and Discussion

- The TinyStories dataset provided short stories suitable for experimenting with language modelling.
- Character-level tokenisation reduced the vocabulary to 92 unique characters.
- Input and target sequences were successfully prepared for next-character prediction.
- The Transformer model generated prediction scores with the expected dimensions.
- Training and validation losses decreased during the initial training experiment.
- Increasing training iterations improved validation loss and perplexity.
- The model generated story-like text but still produced grammatical and spelling errors.
- Saving model checkpoints made it possible to continue experiments without rebuilding the model from the beginning.

## 20. Challenges, Limitations and Future Improvements

| Challenge / Limitation | Possible Improvement |
|---|---|
| Character-level tokenisation requires many prediction steps. | Experiment with subword tokenisation. |
| Training used only 10,000 stories. | Explore training with a larger dataset subset. |
| The model was trained using CPU execution. | Use GPU acceleration where available. |
| Generated stories contained grammatical errors and incomplete sentences. | Experiment with larger architectures and longer training. |
| Only training iterations were changed in the comparison experiment. | Compare different numbers of Transformer layers, attention heads and embedding dimensions. |
| The model was evaluated using loss and perplexity. | Add further qualitative and quantitative text-generation evaluation. |

## 21. Contributions

The practical work included:

- Loading and exploring the TinyStories dataset.
- Implementing character-level tokenisation and data preparation.
- Developing the Transformer architecture using PyTorch.
- Training and evaluating the language model.
- Conducting the 500-versus-1,500-iteration experiment.
- Generating stories and analysing the model output.
- Saving model checkpoints and preparing project documentation.

## 22. Learning Outcomes

Through this laboratory practical, I gained experience in:

- Understanding the fundamentals of Transformer language models.
- Loading and exploring datasets using Hugging Face.
- Applying character-level tokenisation.
- Preparing sequences for next-character prediction.
- Implementing Transformer components using PyTorch.
- Understanding masked self-attention and positional embeddings.
- Training neural language models using backpropagation.
- Monitoring training and validation loss.
- Evaluating language models using perplexity.
- Generating text using a trained model.
- Saving and reloading model checkpoints.
- Analysing the effect of additional training iterations.

## 23. Conclusion

This practical successfully demonstrated the development of a small Transformer-based language model using PyTorch and the TinyStories dataset.

The model was trained using character-level tokenisation and evaluated through training loss, validation loss and perplexity. The additional experiment showed that increasing training iterations from 500 to 1,500 improved validation loss from 2.2564 to 1.7394 and reduced perplexity from 9.5487 to 5.6941.

Although the model demonstrated improved next-character prediction, the generated stories still contained language errors and inconsistencies. Overall, this practical provided valuable experience in Transformer architecture, language model training, evaluation and text generation.

## 24. References

1. Hugging Face. [TinyStories Dataset](https://huggingface.co/datasets/roneneldan/TinyStories).
2. PyTorch. [PyTorch Documentation](https://pytorch.org/docs/stable/index.html).
3. PyTorch. [Neural Network Documentation](https://pytorch.org/docs/stable/nn.html).
4. Vaswani, A. et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762).