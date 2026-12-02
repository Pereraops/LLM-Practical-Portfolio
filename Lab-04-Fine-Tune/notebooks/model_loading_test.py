
# Import Hugging Face model loading tools and PyTorch for GPU execution
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Model Configuration
# Select the pre-trained Qwen model for the initial loading test
model_name = "Qwen/Qwen2.5-0.5B-Instruct"

# Load the Tokenizer
# Load the tokenizer required to convert text into model input tokens
print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(model_name)

# Load the Base Model
# Load the pre-trained language model using the available device
print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    dtype=torch.float16,
    device_map="auto"
)

# Display Model Loading Information
# Confirm successful loading and display the model and device details
print("\nModel loaded successfully!")
print("Model:", model_name)
print("Device:", model.device)
print("GPU:", torch.cuda.get_device_name(0))

# Test Text Generation
# Define a sample customer-support question to test the model's response generation
prompt = "What products does ByteHub Computers sell?"

# Tokenize the prompt and move the input tensors to the model device
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

# Generate a response using sampling with a maximum of 100 new tokens
outputs = model.generate(
    **inputs,
    max_new_tokens=100,
    temperature=0.7,
    do_sample=True
)

# Decode the generated tokens into readable text
response = tokenizer.decode(outputs[0], skip_special_tokens=True)

# Display the Generated Response
# Print the model-generated answer for the sample prompt
print("\nGenerated Response:")
print(response)
