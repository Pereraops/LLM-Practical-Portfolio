
# Import libraries for model training, numerical operations and reproducibility
import torch
import numpy as np
import random

# Import Hugging Face tools for loading and quantising the language model
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    BitsAndBytesConfig
)

# Import PEFT, TRL and Datasets components for parameter-efficient fine-tuning
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer
from datasets import load_dataset

# Define the system instruction for the ByteHub customer-support assistant
SYSTEM_PROMPT = "You are the customer-support assistant for ByteHub Computers, a computer shop. Answer clearly and briefly."

# Reproducibility Configuration
# Set a fixed random seed to make the training process more reproducible
SEED = 42

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

# Model Configuration
# Specify the pre-trained Qwen model selected for fine-tuning
MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

# GPU Configuration
# Ensure that a CUDA-compatible GPU is available before starting training
if not torch.cuda.is_available():
    raise RuntimeError("CUDA GPU is not available!")

# Check whether the available GPU supports BF16 mixed precision
use_bf16 = torch.cuda.is_bf16_supported()

# Select the supported data type for model computations
compute_dtype = (
    torch.bfloat16 if use_bf16 else torch.float16
)

# Display the selected model and GPU configuration
print("QLoRA Fine-Tuning Setup")
print("-----------------------")
print("Model:", MODEL_NAME)
print("GPU:", torch.cuda.get_device_name(0))
print("GPU Memory:",
      round(torch.cuda.get_device_properties(0).total_memory / 1024**3, 2),
      "GB")
print("Mixed Precision:", "BF16" if use_bf16 else "FP16")

# 4-Bit Quantisation Configuration
# Configure NF4 quantisation with double quantisation to reduce GPU memory usage
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=compute_dtype
)

# Display the created quantisation configuration
print("\n4-bit quantisation configuration created!")
print(bnb_config)

# Test BitsAndBytes Support
# Verify that the 4-bit quantisation configuration can be created successfully
print("\nTesting BitsAndBytes 4-bit support...")

try:
    test_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=compute_dtype
    )

    print("4-bit configuration test: PASSED")
    print("Quantisation type:", test_config.bnb_4bit_quant_type)

except Exception as e:
    # Display the error details if the quantisation test fails
    print("4-bit configuration test: FAILED")
    print("Error:", e)

# Load the Tokenizer
# Load the tokenizer associated with the selected Qwen model
    print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Assign the end-of-sequence token as the padding token when needed
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

# Display the tokenizer loading status and padding token
print("Tokenizer loaded successfully!")
print("Padding token:", tokenizer.pad_token)

# Load the Quantised Base Model
# Load the pre-trained model using the configured 4-bit quantisation settings
print("\nLoading Qwen model in 4-bit mode...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    quantization_config=bnb_config,
    device_map={"": 0}
)

# Display the model loading status and allocated GPU memory
print("\n4-bit model loaded successfully!")
print("Model device:", model.device)


print(
    "GPU memory used:",
    round(torch.cuda.memory_allocated() / 1024**3, 2),
    "GB"
)

# Load and Split the Dataset
# Load the ByteHub customer-support question-and-answer dataset from JSON
print("\nLoading prepared dataset...")

dataset = load_dataset(
    "json",
    data_files="computer_shop_dataset.json",
    split="train"
)

# Divide the dataset into training and validation subsets using the fixed seed
split = dataset.train_test_split(
    test_size=0.1,
    seed=SEED
)

# Assign the training and validation subsets for model fine-tuning
train_ds = split["train"]
eval_ds = split["test"]

# Display the dataset split information
print("\nDataset loaded successfully!")
print("Total records:", len(dataset))
print("Training records:", len(train_ds))
print("Validation records:", len(eval_ds))

# Configure LoRA Adapters
# Prepare the quantised model for k-bit parameter-efficient training
print("\nConfiguring LoRA...")

from peft import prepare_model_for_kbit_training, get_peft_model

model = prepare_model_for_kbit_training(model)

# Define the LoRA adapter settings and target model projection modules
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=[
        "q_proj",
        "k_proj",
        "v_proj",
        "o_proj",
        "gate_proj",
        "up_proj",
        "down_proj"
    ]
)

# Apply the configured LoRA adapters to the base model
model = get_peft_model(model, lora_config)

# Display the adapter configuration and trainable parameter information
print("\nLoRA configuration applied successfully!")

model.print_trainable_parameters()

# Configure Supervised Fine-Tuning
# Import the SFT configuration and trainer components
from trl import SFTConfig, SFTTrainer

# Define the training parameters for supervised fine-tuning
print("\nConfiguring SFT Trainer...")

training_args = SFTConfig(
    output_dir="lab04-checkpoints",
    num_train_epochs=6,
    per_device_train_batch_size=2,
    per_device_eval_batch_size=2,
    gradient_accumulation_steps=2,
    learning_rate=2e-4,
    lr_scheduler_type="cosine",
    warmup_steps=1,
    weight_decay=0.01,
    logging_steps=1,
    eval_strategy="epoch",
    save_strategy="no",
    gradient_checkpointing=False,
    fp16=not use_bf16,
    bf16=use_bf16,
    report_to="none",
    seed=SEED
)

# Display the configured supervised fine-tuning arguments
print("Training arguments configured successfully!")
print(training_args)
print("\nFormatting conversational dataset...")

# Format Dataset Conversations
# Convert each question-answer record into a system, user and assistant conversation
def format_chat_example(example):
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": example["question"]
        },
        {
            "role": "assistant",
            "content": example["answer"]
        }
    ]

    # Apply the tokenizer chat template and return the formatted conversation
    return {
        "text": tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=False
        )
    }

# Apply the conversation formatting function to both dataset subsets
train_ds = train_ds.map(format_chat_example)
eval_ds = eval_ds.map(format_chat_example)

# Display dataset sizes and an example of the formatted conversation
print("Training dataset formatted:", len(train_ds))
print("Validation dataset formatted:", len(eval_ds))
print("\nSample formatted conversation:")
print(train_ds[0]["text"])

# Initialise the SFT Trainer
# Create the trainer using the model, training settings and prepared datasets
print("\nInitializing SFT Trainer...")

trainer = SFTTrainer(
    model=model,
    args=training_args,
    train_dataset=train_ds,
    eval_dataset=eval_ds,
    processing_class=tokenizer
)

# Confirm that the trainer has been initialised successfully
print("\nSFT Trainer initialized successfully!")

# Execute QLoRA Fine-Tuning
# Start supervised fine-tuning and collect the training results
print("\nStarting QLoRA fine-tuning...")

train_result = trainer.train()

# Display the fine-tuning completion status and training results
print("\nFine-tuning completed successfully!")
print(train_result)



# Save the Fine-Tuned LoRA Adapter
# Define the directory where the trained adapter and tokenizer will be stored
print("\nSaving fine-tuned LoRA adapter...")

adapter_path = "bytehub-lora-adapter"

# Save the trained adapter configuration, weights and tokenizer files
trainer.model.save_pretrained(adapter_path)
tokenizer.save_pretrained(adapter_path)

# Display the adapter saving confirmation and output directory
print("\nLoRA adapter saved successfully!")
print("Saved location:", adapter_path)
