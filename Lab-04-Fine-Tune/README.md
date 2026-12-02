# PUSL3205 – Lab 04: Fine-Tuning an LLM Using QLoRA

## 1. Lab Overview and Objectives

This practical explores parameter-efficient fine-tuning of a pre-trained Large Language Model (LLM) using **Quantized Low-Rank Adaptation (QLoRA)**.

The `Qwen/Qwen2.5-0.5B-Instruct` model was adapted to a fictional computer shop, **ByteHub Computers**, using a custom customer-support question-and-answer dataset.

### Objectives

- Understand LLM fine-tuning and parameter-efficient adaptation.
- Apply 4-bit quantisation to reduce memory requirements.
- Prepare a domain-specific conversational dataset.
- Configure and train LoRA adapters.
- Evaluate and compare base and fine-tuned model responses.
- Analyse training performance and model limitations.

## 2. Table of Contents

- [3. Technologies and Implementation](#3-technologies-and-implementation)
- [4. Dataset and Model Configuration](#4-dataset-and-model-configuration)
- [5. Training and Workflow](#5-training-and-workflow)
- [6. Results and Evaluation](#6-results-and-evaluation)
- [7. Screenshots and Evidence](#7-screenshots-and-evidence)
- [8. Project Structure and File Descriptions](#8-project-structure-and-file-descriptions)
- [9. How to Run](#9-how-to-run)
- [10. Observations, Limitations and Future Improvements](#10-observations-limitations-and-future-improvements)
- [11. Learning Outcomes](#11-learning-outcomes)
- [12. Conclusion and References](#12-conclusion-and-references)

## 3. Technologies and Implementation

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Deep learning framework |
| Hugging Face Transformers | Loading the pre-trained model |
| Hugging Face Datasets | Dataset preparation |
| PEFT | LoRA configuration |
| TRL | Supervised fine-tuning |
| bitsandbytes | 4-bit quantisation |
| pandas and NumPy | Data processing |
| Matplotlib | Training visualisation |

The practical was implemented using Python scripts in Visual Studio Code.

## 4. Dataset and Model Configuration

### Dataset Preparation

A custom dataset containing **51 question-and-answer pairs** was developed for ByteHub Computers.

The dataset covers:

- Computer and laptop products
- Product specifications
- Warranty and return policies
- Repair services
- Payment methods
- Hardware upgrades
- Customer recommendations

| Dataset Split | Records |
|---|---:|
| Training | 45 |
| Validation | 6 |
| Total | 51 |

The dataset was divided using a 90/10 split with random seed 42.

### Base Model

`Qwen/Qwen2.5-0.5B-Instruct`

### QLoRA Configuration

| Parameter | Value |
|---|---|
| Quantisation | 4-bit NF4 |
| Double quantisation | Enabled |
| Compute type | BF16, where supported; otherwise FP16 |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Bias | None |
| Task type | Causal Language Modelling |
| Target modules | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |

## 5. Training and Workflow

The practical followed these stages:

```text
Environment Verification
          |
          v
    Load Base Model
          |
          v
    4-bit Quantisation
          |
          v
    Dataset Preparation
          |
          v
    Configure LoRA
          |
          v
    Supervised Fine-Tuning
          |
          v
    Save LoRA Adapter
          |
          v
    Evaluate Fine-Tuned Model
          |
          v
    Compare Model Responses
```

### Training Configuration

| Parameter | Value |
|---|---|
| Epochs | 6 |
| Training batch size | 2 |
| Evaluation batch size | 2 |
| Gradient accumulation | 2 |
| Effective batch size | 4 |
| Learning rate | 0.0002 |
| Scheduler | Cosine |
| Warm-up steps | 1 |
| Weight decay | 0.01 |
| Random seed | 42 |

The model was fine-tuned using Hugging Face TRL's `SFTTrainer`. The trained LoRA adapter and tokenizer were saved in the `bytehub-lora-adapter/` directory.

## 6. Results and Evaluation

### Training Results

The evaluation loss recorded across six epochs was:

| Epoch | Evaluation Loss |
|---:|---:|
| 1 | 0.8982 |
| 2 | 0.7751 |
| 3 | 0.7932 |
| 4 | 0.9579 |
| 5 | 1.1250 |
| 6 | 1.1130 |

<badge color="success">Best evaluation loss: 0.7751</badge>

The lowest evaluation loss occurred at Epoch 2. The subsequent increase suggests possible overfitting during later training epochs.

### Base Model vs Fine-Tuned Model

Both models were evaluated using the same five customer-support questions.

| Evaluation Area | Base Model | Fine-Tuned Model |
|---|---|---|
| Response style | General explanations | More concise responses |
| Domain knowledge | Limited business-specific context | More ByteHub-focused |
| Customer support | General-purpose answers | More business-oriented answers |
| Policy consistency | Generic information | Some inconsistent details remained |

The fine-tuned model produced more domain-specific responses. However, some answers contained unsupported or inconsistent policy details. For example, the models generated different return periods.

This comparison was qualitative and based on five questions; it does not establish a statistically reliable accuracy score.

## 7. Screenshots and Evidence

The following screenshots provide selected evidence of the practical. All screenshots are retained in the `screenshots/` directory.

| Screenshot | Evaluation |
|---|---|
| [01 – Environment Setup](screenshots/01_environment_setup.png) | Demonstrates GPU and CUDA environment verification. |
| [02 – Dataset Preparation](screenshots/02_dataset_preparation.png) | Shows the custom ByteHub dataset preparation. |
| [03 – Baseline Evaluation](screenshots/03_baseline_evaluation.png) | Shows the original model's responses before fine-tuning. |
| [04 – LoRA Configuration](screenshots/04_lora_configuration.png) | Demonstrates the LoRA parameter configuration. |
| [05 – Training Results](screenshots/05_training_results.png) | Provides evidence of the fine-tuning process. |
| [06 – Evaluation Loss Graph](screenshots/06_evaluation_loss_graph.png) | Shows evaluation loss across the training epochs. |
| [07 – Saved LoRA Adapter](screenshots/07_saved_lora_adapter.png) | Confirms the saved adapter files. |
| [08 – Fine-Tuned Evaluation](screenshots/08_fine_tuned_evaluation.png) | Shows responses generated by the fine-tuned model. |
| [09 – Model Comparison](screenshots/09_model_comparison.png) | Compares the base and fine-tuned model responses. |

Additional updated evaluation screenshots are available in the same folder.

## 8. Project Structure and File Descriptions

```text
Lab-04-Fine-Tune/
│
├── README.md
├── computer_shop_dataset.json
├── requirements-lab04.txt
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
├── results/
│   ├── baseline_results.csv
│   ├── fine_tuned_results.csv
│   ├── model_comparison_results.csv
│   ├── evaluation_loss.png
│   └── training_loss.png
│
├── bytehub-lora-adapter/
│   ├── adapter_config.json
│   ├── adapter_model.safetensors
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   └── chat_template.jinja
│
└── screenshots/
    └── Practical implementation screenshots
```

### Important Files

| File / Folder | Description |
|---|---|
| `environment_check.py` | Checks PyTorch, CUDA and GPU availability. |
| `model_loading_test.py` | Tests loading the pre-trained model. |
| `prepare_dataset.py` | Creates the custom customer-support dataset. |
| `baseline_evaluation.py` | Evaluates the original model. |
| `lora_finetuning.py` | Performs QLoRA configuration and fine-tuning. |
| `fine_tuned_evaluation.py` | Evaluates the fine-tuned model. |
| `model_comparison.py` | Compares the evaluation outputs. |
| `training_visualization.py` | Generates the evaluation-loss visualisation. |
| `results/` | Contains evaluation CSV files and training graphs. |
| `bytehub-lora-adapter/` | Contains the trained LoRA adapter and tokenizer files. |
| `screenshots/` | Contains practical implementation evidence. |

## 9. How to Run

1. Open the `Lab-04-Fine-Tune` folder in Visual Studio Code.
2. Select the Python environment containing the required libraries.
3. Install the dependencies listed in `requirements-lab04.txt`.
4. Run the Python scripts from the Lab 04 project directory in the appropriate order.
5. Review the generated CSV files and visualisations in the `results/` directory.

**Note:** A compatible NVIDIA GPU and CUDA environment are required for the GPU-based QLoRA training workflow. An internet connection may be required to download the base model.

## 10. Observations, Limitations and Future Improvements

### Observations

- QLoRA reduced the memory requirements of model fine-tuning.
- The fine-tuned model generated more business-specific responses.
- The lowest evaluation loss was achieved at Epoch 2.
- Evaluation loss increased during later epochs, suggesting possible overfitting.

### Limitations

- The dataset contained only 51 records.
- The validation set contained only six records.
- Evaluation used only five questions.
- Some generated answers contained inconsistent business-policy information.

### Future Improvements

- Expand the dataset with more diverse and verified examples.
- Use a larger validation and test dataset.
- Experiment with different LoRA configurations and training epochs.
- Apply early stopping or select the best-performing checkpoint.
- Explore Retrieval-Augmented Generation (RAG) for access to verified business information.

## 11. Learning Outcomes

Through this practical, I gained experience in:

- Understanding LLM fine-tuning and QLoRA.
- Applying 4-bit quantisation.
- Configuring LoRA adapters using PEFT.
- Preparing conversational datasets.
- Fine-tuning models using Hugging Face tools.
- Monitoring training and evaluation loss.
- Comparing base and fine-tuned model responses.
- Identifying limitations in generative AI outputs.

## 12. Conclusion and References

### Conclusion

This practical demonstrated how a pre-trained Large Language Model can be adapted to a specific customer-support domain using QLoRA.

The Qwen2.5-0.5B-Instruct model was fine-tuned using a custom ByteHub Computers dataset. The fine-tuned model produced more domain-specific responses than the original model, demonstrating the potential of parameter-efficient fine-tuning.

However, the experiment also highlighted the importance of dataset quality, careful evaluation and factual consistency.

Overall, this practical provided hands-on experience in model quantisation, LoRA configuration, supervised fine-tuning and LLM evaluation.

### References

- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Hugging Face Datasets](https://huggingface.co/docs/datasets)
- [Hugging Face PEFT](https://huggingface.co/docs/peft)
- [Hugging Face TRL](https://huggingface.co/docs/trl)
- [bitsandbytes](https://huggingface.co/docs/bitsandbytes)
- [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
