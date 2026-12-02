# Lab 04 – Fine-Tuning an LLM using LoRA / QLoRA

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Student:** Parami  
**Domain:** Customer-support assistant for a fictional computer shop – ByteHub Computers  
**Base model:** `Qwen/Qwen2.5-0.5B-Instruct`  
**Fine-tuning method:** QLoRA (4-bit NF4 quantisation with LoRA adapters)  
**Frameworks:** Hugging Face Transformers, PEFT and TRL  
**Programming language:** Python

---

## 1. Repository Structure

```text
Lab-04-Fine-Tune/
│
├── README.md
├── computer_shop_dataset.json
├── baseline_results.csv
├── fine_tuned_results.csv
├── model_comparison_results.csv
├── evaluation_loss.png
│
├── bytehub-lora-adapter/
│   ├── adapter_config.json
│   ├── adapter_model.safetensors
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   └── chat_template.jinja
│
├── notebooks/
│   ├── environment_check.py
│   ├── model_loading_test.py
│   ├── prepare_dataset.py
│   ├── baseline_evaluation.py
│   ├── lora_finetuning.py
│   ├── fine_tuned_evaluation.py
│   ├── model_comparison.py
│   └── training_visualization.py
│
└── screenshots/
    └── Practical implementation evidence
```

The project is organised into Python implementation scripts, dataset and evaluation outputs, the saved LoRA adapter, visualisation results and screenshots documenting the practical activities.

## 2. How to Run

### Requirements

- Windows 10/11
- Python 3.12
- NVIDIA GPU with CUDA support
- Visual Studio Code
- An active Python virtual environment

### Environment Setup

The practical was implemented locally using an NVIDIA GeForce RTX 4060 Laptop GPU with 8 GB VRAM.

The Python environment was configured with the required libraries:

- PyTorch
- Transformers
- Datasets
- PEFT
- TRL
- Accelerate
- BitsAndBytes
- Pandas
- Matplotlib

### Running the Implementation

Activate the virtual environment and navigate to the `Lab-04-Fine-Tune` directory.

Run the scripts in the following order:

1. `environment_check.py` – verify the Python environment and GPU.
2. `model_loading_test.py` – load and test the original Qwen model.
3. `prepare_dataset.py` – prepare the ByteHub customer-support dataset.
4. `baseline_evaluation.py` – evaluate the original model.
5. `lora_finetuning.py` – fine-tune the model using QLoRA.
6. `fine_tuned_evaluation.py` – evaluate the fine-tuned model.
7. `model_comparison.py` – compare both models.
8. `training_visualization.py` – generate the evaluation-loss graph.

Example command:

```powershell
python .\notebooks\environment_check.py
```

The remaining scripts can be executed using the same command format, replacing the filename.

**Note:** The fine-tuned evaluation requires the saved adapter in `bytehub-lora-adapter/`. The comparison script requires both evaluation CSV files.

## 3. Step 1 – Libraries and Environment

The practical was implemented using Python 3.12.10 in a local virtual environment on Windows.

The following libraries were used:

| Library | Installed version | Purpose |
|---|---:|---|
| PyTorch | 2.6.0+cu124 | Deep learning and GPU computation |
| Transformers | 5.24.0 | Loading the pretrained Qwen model |
| Datasets | 5.2.0 | Loading and preparing the dataset |
| PEFT | 0.22.0 | Parameter-Efficient Fine-Tuning using LoRA |
| TRL | 1.19.0 | Supervised fine-tuning using SFTTrainer |
| Accelerate | 1.16.0 | Model and device management |
| BitsAndBytes | 0.50.2 | 4-bit model quantisation |
| Pandas | 3.1.1 | Evaluation results and CSV files |
| Matplotlib | 3.11.2 | Evaluation-loss visualisation |
| NumPy | 2.5.5 | Numerical operations |

PyTorch was installed with CUDA 12.4 support (`cu124`), enabling GPU acceleration.

The required libraries were installed and verified inside the project's virtual environment before running the practical implementation.

## 4. Step 2 – GPU Configuration

The practical was executed locally using an NVIDIA GeForce RTX 4060 Laptop GPU.

| Item | Verified value |
|---|---|
| GPU | NVIDIA GeForce RTX 4060 Laptop GPU |
| GPU memory | 8.0 GB |
| CUDA available | True |
| PyTorch version | 2.6.0+cu124 |
| CUDA version | 12.4 |
| BF16 support | True |
| Mixed precision | BF16 |

**Why is a GPU useful for LLM fine-tuning?**

Fine-tuning involves computationally intensive matrix operations during the forward and backward passes of a neural network. GPUs perform these operations in parallel, making model training faster than CPU-based processing.

The RTX 4060 supports CUDA acceleration and BF16 mixed precision. These capabilities, together with 4-bit quantisation, helped make QLoRA fine-tuning possible within the laptop's 8 GB GPU memory.

![GPU environment verification](screenshots/01_environment_setup.png)

## 5. Step 3 – Dataset Preparation

A small, domain-specific customer-support dataset was created for ByteHub Computers, a fictional computer shop. It contains 51 question-and-answer pairs covering topics such as:

- Product information
- Laptop warranties
- Returns and refunds
- Payment methods
- Repairs and technical support
- Product upgrades

The dataset was stored in JSON format in `computer_shop_dataset.json`.

**Dataset split**

| Dataset | Number of records |
|---|---:|
| Total records | 51 |
| Training set | 45 |
| Validation set | 6 |

A random seed of 42 was used to make the dataset split reproducible.

The training data was used to fine-tune the model, while the validation data was used to evaluate its performance during training.

**Implementation:** `notebooks/prepare_dataset.py`

**Evidence:** `screenshots/02_dataset_preparation.png`

## 6. Step 4 – Baseline Model Evaluation

Before fine-tuning, the pre-trained Qwen2.5-0.5B-Instruct model was evaluated to understand its initial customer-support response quality.

Five questions related to ByteHub Computers were used for the baseline evaluation:

1. How long is the warranty on laptops?
2. What is the return policy at ByteHub Computers?
3. Does ByteHub Computers offer laptop repairs?
4. What payment methods are accepted?
5. Can I upgrade the RAM in my laptop?

The model generated responses without any task-specific fine-tuning. These responses were recorded in `baseline_results.csv` for later comparison.

This evaluation provided a baseline for identifying how well the original model handled the computer-shop customer-support questions.

**Implementation:** `notebooks/baseline_evaluation.py`

**Results:** `baseline_results.csv`

**Evidence:** `screenshots/03_baseline_evaluation.png` and `screenshots/10_baseline_evaluation_updated.png`

## 7. Step 5 – LoRA/QLoRA Configuration

The Qwen2.5-0.5B-Instruct model was fine-tuned using **QLoRA (Quantised Low-Rank Adaptation)** with the PEFT library.

QLoRA combines 4-bit model quantisation with LoRA adapters. This reduces GPU memory requirements while allowing selected model parameters to be adapted for the customer-support task.

### 7.1 Quantisation Configuration

| Parameter | Value |
|---|---|
| Quantisation | 4-bit |
| Quantisation type | NF4 |
| Double quantisation | Enabled |
| Compute data type | BF16 |

### 7.2 LoRA Configuration

| Parameter | Value |
|---|---|
| LoRA rank (r) | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Bias | None |
| Task type | Causal Language Modelling |

The LoRA adapters were applied to the attention and feed-forward projection modules:

`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, and `down_proj`.

### 7.3 Training Configuration

| Parameter | Value |
|---|---|
| Number of epochs | 6 |
| Training batch size | 2 |
| Evaluation batch size | 2 |
| Gradient accumulation steps | 2 |
| Effective batch size | 4 |
| Learning rate | 0.0002 |
| Scheduler | Cosine |
| Warm-up steps | 1 |
| Weight decay | 0.01 |
| Evaluation strategy | Every epoch |
| Mixed precision | BF16 |

The batch size was set to 2 to accommodate the laptop's 8 GB GPU memory. Gradient accumulation was used to achieve an effective batch size of 4.

**Implementation:** `notebooks/lora_finetuning.py`

**Evidence:** `screenshots/04_lora_configuration.png`

## 8. Step 6 – Fine-Tuning and Training Results

The model was fine-tuned using the prepared ByteHub Computers dataset and the QLoRA configuration described in Section 7.

Training was completed successfully over 6 epochs, with evaluation performed at the end of each epoch.

### 8.1 Evaluation Loss

The validation loss recorded during training was:

| Epoch | Evaluation Loss |
|---:|---:|
| 1 | 0.8982 |
| 2 | 0.7751 |
| 3 | 0.7932 |
| 4 | 0.9579 |
| 5 | 1.1250 |
| 6 | 1.1130 |

The lowest evaluation loss was **0.7751 at Epoch 2**. The loss increased during the later epochs, which may indicate overfitting.

### 8.2 Training Loss Visualisation

The evaluation-loss graph was generated using Matplotlib to visualise the model's validation performance across the six epochs.

![Evaluation Loss](evaluation_loss.png)

### 8.3 Saved LoRA Adapter

After fine-tuning, the LoRA adapter was saved in the `bytehub-lora-adapter/` directory. This allows the trained adapter to be loaded alongside the original base model.

**Implementation:** `notebooks/lora_finetuning.py` and `notebooks/training_visualization.py`

**Output:** `bytehub-lora-adapter/`

**Evidence:** `screenshots/05_training_results.png`, `screenshots/06_evaluation_loss_graph.png` and `screenshots/07_saved_lora_adapter.png`

## 9. Step 7 – Fine-Tuned Model Evaluation

After fine-tuning, the saved LoRA adapter was loaded together with the original Qwen2.5-0.5B-Instruct model.

The fine-tuned model was evaluated using the same five customer-support questions from the baseline evaluation. Using identical questions makes it easier to compare the responses before and after fine-tuning.

The generated responses were recorded in `fine_tuned_results.csv`.

This evaluation helped examine whether fine-tuning improved the model's ability to generate responses related to the ByteHub Computers domain.

**Implementation:** `notebooks/fine_tuned_evaluation.py`

**Results:** `fine_tuned_results.csv`

**Evidence:** `screenshots/08_fine_tuned_evaluation.png` and `screenshots/11_fine_tuned_evaluation_updated.png`

## 10. Step 8 – Baseline and Fine-Tuned Model Comparison

The responses from the baseline model and the fine-tuned model were compared to examine the effect of QLoRA fine-tuning.

Both models were evaluated using the same five customer-support questions to maintain consistency.

The comparison was performed by combining the baseline and fine-tuned evaluation results into a single CSV file.

**Comparison output:** `model_comparison_results.csv`

### Observations

- The baseline model generally produced more generic responses.
- The fine-tuned model generated responses that were more specific to the ByteHub Computers customer-support domain.
- The fine-tuned model demonstrated knowledge of topics such as warranties, returns, payments, repairs and upgrades.
- However, some generated answers contained inconsistent or potentially incorrect business-policy details.

These observations suggest that fine-tuning helped adapt the model's responses to the target domain, but it did not guarantee factual accuracy.

**Implementation:** `notebooks/model_comparison.py`

**Evidence:** `screenshots/09_model_comparison.png` and `screenshots/12_model_comparison_updated.png`

## 11. Observations, Challenges and Learning Outcomes

### 11.1 Observations

During the practical implementation, the following observations were made:

- The baseline model generated relatively generic responses to computer-shop customer-support questions.
- After QLoRA fine-tuning, the model produced more domain-specific responses.
- The lowest evaluation loss was achieved at Epoch 2 (0.7751).
- The increase in evaluation loss during later epochs may indicate overfitting.
- Although the fine-tuned model generated more relevant responses, some answers still contained inconsistent or potentially incorrect information.

### 11.2 Challenges

Some of the challenges encountered during implementation included:

- Configuring the local Python environment and required libraries.
- Setting up GPU acceleration and verifying CUDA compatibility.
- Managing the limited 8 GB GPU memory during model loading and fine-tuning.
- Adapting the implementation to run locally on Windows instead of relying on a cloud-based environment.
- Ensuring that both models were evaluated using identical questions.

### 11.3 Learning Outcomes

Through this practical, I gained experience in:

- Understanding the concepts of fine-tuning, LoRA and QLoRA.
- Loading and configuring a pre-trained language model.
- Preparing a domain-specific dataset for fine-tuning.
- Applying 4-bit quantisation to reduce GPU memory requirements.
- Configuring LoRA adapters using the PEFT library.
- Fine-tuning a language model using Hugging Face tools.
- Evaluating and comparing baseline and fine-tuned model responses.
- Analysing evaluation loss and identifying possible overfitting.
- Saving and reusing trained LoRA adapters.

Overall, this practical improved my understanding of parameter-efficient fine-tuning and the practical challenges of adapting large language models to a specific domain.

## 12. References

The following academic papers and technical documentation were used as references for the concepts, frameworks and tools applied in this practical.

1. Hu, E. J., et al. (2021). *LoRA: Low-Rank Adaptation of Large Language Models.* arXiv. https://arxiv.org/abs/2106.09685

2. Dettmers, T., et al. (2023). *QLoRA: Efficient Finetuning of Quantized LLMs.* arXiv. https://arxiv.org/abs/2305.14314

3. Hugging Face. *Transformers Documentation.* https://huggingface.co/docs/transformers

4. Hugging Face. *PEFT Documentation.* https://huggingface.co/docs/peft

5. Hugging Face. *TRL Documentation.* https://huggingface.co/docs/trl

6. Hugging Face. *Bitsandbytes Documentation.* https://huggingface.co/docs/bitsandbytes

7. Qwen. *Qwen2.5-0.5B-Instruct Model Card.* https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
