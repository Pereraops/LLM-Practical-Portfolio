
# Import PyTorch and the Hugging Face classes required to load the model and tokenizer
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# Model Configuration
# Define the pre-trained Qwen model used for baseline evaluation
MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

# Device Configuration
# Select the GPU when CUDA is available, otherwise use the CPU
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Display the model and execution device information
print("Baseline Evaluation")
print("-------------------")
print("Model:", MODEL_NAME)
print("Device:", DEVICE)

# Display the GPU name when CUDA is being used
if DEVICE == "cuda":
    print("GPU:", torch.cuda.get_device_name(0))

# Load the Tokenizer
# Load the tokenizer associated with the selected pre-trained model
print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Tokenizer loaded successfully!")

# Load the Base Model
# Load the original language model onto the available device
print("\nLoading base model...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    dtype=torch.float16,
    device_map="auto"
)

print("Base model loaded successfully!")
print("Model device:", model.device)

# Prepare Evaluation Questions
# Define five customer-support questions for testing the original model
test_questions = [
    "How long is the warranty on laptops?",
    "What is the return policy at ByteHub Computers?",
    "Does ByteHub Computers offer laptop repairs?",
    "What payment methods are accepted?",
    "Can I upgrade the RAM in my laptop?"
]

print("\nNumber of test questions:", len(test_questions))

# Generate Baseline Responses
# Initialise a list to store each question and its generated response
print("\nGenerating baseline responses...")

baseline_results = []

# Process each evaluation question individually
for question in test_questions:

    # Format the question as a user message for the chat template
    messages = [
        {"role": "user", "content": question}
    ]

    # Convert the message into the model's expected chat prompt format
    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    # Tokenize the prompt and move the input tensors to the model device
    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(model.device)

    # Generate a response without calculating gradients
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False
        )

    # Decode only the newly generated tokens into readable text
    response = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    # Store the evaluation question and its generated answer
    baseline_results.append({
        "question": question,
        "answer": response
    })

    # Display the question and the corresponding baseline response
    print("\nQuestion:", question)
    print("Baseline Answer:", response)
    print("-" * 60)

    import pandas as pd

# Save Baseline Results
# Convert the collected evaluation results into a Pandas DataFrame
df = pd.DataFrame(baseline_results)

# Export the baseline evaluation results to a CSV file
output_file = "baseline_results.csv"
df.to_csv(output_file, index=False, encoding="utf-8")

# Display the evaluation completion message and saved file location
print("\nBaseline evaluation completed!")
print("Results saved to:", output_file)
