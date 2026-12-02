
# Import Matplotlib for creating and displaying the evaluation loss graph
import matplotlib.pyplot as plt

# Display the Training Visualisation Heading
# Identify the QLoRA evaluation loss visualisation
print("QLoRA Fine-Tuning - Evaluation Loss")
print("-----------------------------------")

# Define Training Epochs
# Specify the six epochs completed during the fine-tuning process
epochs = [1, 2, 3, 4, 5, 6]

# Evaluation Loss Data
# Store the actual evaluation loss values recorded at each training epoch
evaluation_loss = [0.8982, 0.7751, 0.7932, 0.9579, 1.1250, 1.1130]

# Display the evaluation loss values used to generate the graph
print("\nEvaluation loss:", evaluation_loss)

# Create the Evaluation Loss Graph
# Set the figure dimensions and plot evaluation loss against training epochs
plt.figure(figsize=(9, 5))
plt.plot(epochs, evaluation_loss, marker="o")

# Configure Graph Labels and Appearance
# Add a title, axis labels, epoch markers and grid lines for readability
plt.title("QLoRA Fine-Tuning - Evaluation Loss")
plt.xlabel("Epoch")
plt.ylabel("Evaluation Loss")
plt.xticks(epochs)
plt.grid(True)

# Save and Display the Graph
# Export the evaluation loss visualisation as a high-resolution PNG image
plt.savefig("evaluation_loss.png", dpi=300, bbox_inches="tight")
plt.show()

# Confirm that the evaluation loss graph has been saved
print("\nEvaluation loss graph saved as evaluation_loss.png")
