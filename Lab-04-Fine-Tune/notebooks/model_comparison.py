
# Import Pandas for loading, combining and exporting evaluation results
import pandas as pd

# Display the model comparison heading
print("Base Model vs Fine-Tuned Model Comparison")
print("-----------------------------------------")

# Load Evaluation Results
# Read the baseline and fine-tuned model results from their CSV files
baseline_df = pd.read_csv("baseline_results.csv")
fine_tuned_df = pd.read_csv("fine_tuned_results.csv")

# Create Comparison Table
# Combine the questions and answers from both model evaluations into one DataFrame
comparison_df = pd.DataFrame({
    "Question": baseline_df["question"],
    "Base Model Answer": baseline_df["answer"],
    "Fine-Tuned Answer": fine_tuned_df["Fine-Tuned Answer"]
})

# Display the comparison table creation status and combined results
print("\nComparison table created successfully!")

print("\n", comparison_df.to_string(index=False))

# Save Comparison Results
# Export the combined model responses to a CSV file for further analysis
comparison_df.to_csv("model_comparison_results.csv", index=False)

# Display the export completion message and output file name
print("\nComparison results saved successfully!")
print("File: model_comparison_results.csv")
