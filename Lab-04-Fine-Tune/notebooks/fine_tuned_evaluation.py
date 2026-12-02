
# Import PyTorch and Pandas for model execution and results handling
import torch
import pandas as pd

# Import the model loading tools and PEFT adapter class
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

# Display the fine-tuned model evaluation heading
print("Fine-Tuned Model Evaluation")
print("---------------------------")

# Model Configuration
# Define the base model and the directory containing the trained LoRA adapter
MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER_PATH = "bytehub-lora-adapter"

# Load the Tokenizer
# Load the tokenizer saved with the fine-tuned LoRA adapter
print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(ADAPTER_PATH)

print("Tokenizer loaded successfully!")

# Load the Base Model
# Load the original pre-trained model onto the available device
print("\nLoading base model...")

base_model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    dtype=torch.float16,
    device_map="auto"
)

print("Base model loaded successfully!")
print("Device:", base_model.device)

# Load the Fine-Tuned LoRA Adapter
# Attach the trained LoRA adapter to the original base model
print("\nLoading fine-tuned LoRA adapter...")

model = PeftModel.from_pretrained(
    base_model,
    ADAPTER_PATH
)

# Set the model to evaluation mode for inference
model.eval()

print("Fine-tuned model loaded successfully!")

# Prepare Evaluation Questions
# Define the same five questions used for baseline model evaluation
questions = [
    "How long is the warranty on laptops?",
    "What is the return policy at ByteHub Computers?",
    "Does ByteHub Computers offer laptop repairs?",
    "What payment methods are accepted?",
    "Can I upgrade the RAM in my laptop?"
]

print("\nEvaluation questions prepared:", len(questions))

# Generate Fine-Tuned Model Responses
# Initialise a list to collect the generated answers
print("\nGenerating fine-tuned model responses...")

fine_tuned_answers = []

# Process each customer-support question individually
for question in questions:

    # Prepare the system instruction and user question as chat messages
    messages = [
        {
            "role": "system",
            "content": "You are the customer-support assistant for ByteHub Computers, a computer shop. Answer clearly and briefly."
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # Format the messages using the tokenizer's chat template
    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    # Convert the formatted prompt into input tensors for the model
    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(model.device)

    # Generate the model response without calculating gradients
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    # Decode only the newly generated tokens into readable text
    response = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    # Store the cleaned generated answer in the results list
    fine_tuned_answers.append(response.strip())

    # Display the question and its fine-tuned response
    print("\nQuestion:", question)
    print("Fine-tuned answer:", response.strip())

    # Save Evaluation Results
# Combine the questions and generated answers into a Pandas DataFrame
results_df = pd.DataFrame({
    "Question": questions,
    "Fine-Tuned Answer": fine_tuned_answers
})

# Export the fine-tuned evaluation results to a CSV file
results_df.to_csv("fine_tuned_results.csv", index=False)

# Display the evaluation completion message and output file name
print("\nFine-tuned evaluation results saved!")
print("File: fine_tuned_results.csv")
