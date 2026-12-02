
# Import JSON for saving dataset records and Dataset for creating Hugging Face datasets
import json
from datasets import Dataset

# Reproducibility Configuration
# Set a fixed random seed to ensure consistent dataset splitting
SEED = 42

# System Prompt Configuration
# Define the instruction used to guide the customer-support assistant
SYSTEM_PROMPT = (
    "You are the customer-support assistant for ByteHub Computers, "
    "a computer shop. Answer clearly and briefly."
)

# Customer-Support Dataset
# Define question-and-answer pairs covering different ByteHub Computers support topics
QA_PAIRS = [
    # Store information
    ("What are your opening hours?",
     "ByteHub Computers is open Monday to Saturday from 9:00 AM to 7:00 PM. We are closed on Sundays and public holidays."),
    ("Are you open on Sundays?",
     "No, we are closed on Sundays and public holidays. Our regular hours are Monday to Saturday, 9:00 AM to 7:00 PM."),
    ("How can I contact ByteHub Computers?",
     "Call our hotline on +94 11 555 0123 during opening hours, or email support@bytehub.example."),
    ("How much does the laptop you advertised cost?",
     "Prices vary by model and stock, so please call our hotline or visit the store for the current price."),
    ("Where can I find your price list?",
     "Prices change with stock and supplier rates, so we do not keep a fixed price list. Please call our hotline or visit the store for current prices."),

    # Warranty
    ("How long is the warranty on laptops?",
     "All laptops sold by ByteHub Computers come with a 2-year warranty covering manufacturing defects."),
    ("What warranty do desktop PCs have?",
     "Prebuilt and custom desktop PCs come with a 3-year warranty."),
    ("What is the warranty on SSDs?",
     "SSDs sold by ByteHub Computers have a 3-year warranty."),
    ("Do you give a warranty on RAM?",
     "Yes, all RAM modules sold by ByteHub Computers carry a lifetime warranty."),
    ("How long is the warranty on monitors and peripherals?",
     "Monitors have a 1-year warranty. Keyboards, mice and other peripherals have a 6-month warranty."),
    ("Does the warranty cover accidental damage?",
     "No. Liquid damage and physical damage are not covered by the warranty, but we offer paid repairs at a discounted rate."),
    ("Can I extend my laptop warranty?",
     "Yes. You can add one extra year of warranty for 8% of the laptop price, as long as you buy it within 30 days of purchase."),

    # Returns and refunds
    ("What is your return policy?",
     "You can return unopened items in their original packaging within 14 days of purchase. Please bring your receipt."),
    ("What should I do if I receive a defective item?",
     "Bring it back with your receipt within 7 days of purchase and we will exchange it for a free replacement."),
    ("Do you offer refunds?",
     "Refunds are given only for unopened items returned within 14 days. Opened items can be exchanged or repaired under warranty."),

    # Payments, discounts and delivery
    ("What payment methods do you accept?",
     "We accept cash, debit and credit cards, bank transfers and QR payments."),
    ("Do you offer instalment plans?",
     "Yes. For purchases above Rs. 50,000 you can pay in up to 12 monthly instalments at 0% interest using selected credit cards."),
    ("Do you have a student discount?",
     "Yes. With a valid student ID you get 5% off laptops and 10% off accessories."),
    ("Do you deliver?",
     "Yes, we deliver island-wide in 2 to 4 working days. Delivery is free for orders above Rs. 50,000, otherwise it is a flat Rs. 600."),
    ("Do you price-match?",
     "Yes. We match a lower price from a local authorised dealer for the same in-stock model if you show proof."),
    ("Do you sell gift cards?",
     "Yes, gift cards are available in Rs. 5,000, Rs. 10,000 and Rs. 25,000 values and are valid for 12 months."),
    ("Do you give invoices?",
     "Every purchase comes with an invoice and warranty card. Businesses can request a VAT invoice."),
    ("Do you offer discounts for bulk business orders?",
     "Yes. Orders of 10 or more units qualify for a business discount. Email corporate@bytehub.example for a quote."),

    # Products
    ("Which laptop brands do you sell?",
     "We sell Dell, HP, Lenovo, ASUS, Acer and MSI laptops."),
    ("Do you sell gaming laptops?",
     "Yes, we stock gaming laptops with NVIDIA RTX graphics from ASUS ROG, MSI, Lenovo Legion and Acer Nitro."),
    ("Which graphics cards do you stock?",
     "We stock NVIDIA GeForce RTX and AMD Radeon graphics cards."),
    ("Do you sell SSDs?",
     "Yes, we sell SATA and NVMe SSDs from Samsung, Kingston and WD."),
    ("Do you sell RAM?",
     "Yes, we sell DDR4 and DDR5 memory from Kingston and Corsair."),
    ("Do you sell printers?",
     "Yes, we sell inkjet and laser printers from Canon, HP and Epson, each with a 1-year warranty."),
    ("Do you sell software licences?",
     "Yes, we sell genuine Windows and Microsoft Office licences."),
    ("Do you sell refurbished laptops?",
     "Yes. Our refurbished laptops pass a 40-point inspection and come with a 6-month warranty."),
    ("Do new laptops come with any freebies?",
     "Every new laptop comes with a free carry bag."),
    ("Which laptop do you recommend for university students?",
     "For most students we recommend at least 16 GB RAM, a 512 GB SSD and an Intel Core i5 or AMD Ryzen 5 processor. Our staff can help you compare models in store."),
    ("Which laptop is best for programming?",
     "Choose 16 GB RAM, an SSD and a Core i5 or Ryzen 5 or better. For machine learning or gaming, pick a model with an NVIDIA RTX GPU."),
    ("Can I trade in my old laptop?",
     "Yes. We accept old laptops as trade-ins and give credit towards a new one. The value is decided after inspection."),
    ("Can I pre-order an item that is out of stock?",
     "Yes. Pay a 20% deposit and we will notify you when it arrives, usually within 7 to 10 days."),

    # Custom builds and upgrades
    ("Do you build custom PCs?",
     "Yes. Choose your parts and we assemble the PC for free when you buy the components from us."),
    ("How long does a custom PC build take?",
     "A custom build takes 2 to 3 working days, including a 24-hour stress test."),
    ("Can I bring my own parts for assembly?",
     "Yes. Assembly of parts not bought from us costs Rs. 5,000."),
    ("Can you upgrade the RAM or SSD in my laptop?",
     "Usually yes. We check compatibility first and the upgrade labour costs Rs. 1,000."),

    # Repairs and services
    ("How much is the repair diagnosis fee?",
     "The diagnosis fee is Rs. 1,500, and it is waived if you go ahead with the repair."),
    ("How long does a laptop repair take?",
     "Most repairs take 3 to 5 working days. If parts must be ordered it can take up to 10 working days."),
    ("Do I need an appointment for a repair?",
     "No, walk-ins are welcome, but booking through our hotline gives you priority."),
    ("What should I bring when I submit a laptop for repair?",
     "Please back up your data first and bring the charger plus your receipt or warranty card."),
    ("How can I check my repair status?",
     "Call our hotline or email support@bytehub.example and quote the job number printed on your repair receipt."),
    ("How much do you charge for virus removal?",
     "Virus removal costs Rs. 3,000 and is usually finished the same day or the next day."),
    ("How much does a Windows installation cost?",
     "Windows installation costs Rs. 2,500, including drivers and basic software."),
    ("Do you offer data backup or recovery?",
     "Data backup costs Rs. 2,000 for up to 500 GB. Recovery from a failed drive is quoted after inspection and starts from Rs. 8,000."),
    ("Can you replace my laptop battery?",
     "Yes. Installation is free and the new battery comes with a 6-month warranty."),
    ("Do you replace broken laptop screens?",
     "Yes. We quote after checking your exact model, and the replacement usually takes 2 to 4 working days."),
    ("Do you provide on-site support for businesses?",
     "Yes. Corporate customers with a support contract get an on-site visit within 24 hours."),
]

# Validate Dataset Size
# Ensure that the dataset contains at least 30 question-and-answer pairs
assert len(QA_PAIRS) >= 30, "The lab requires at least 30 question-and-answer pairs"

# Convert Records into Conversational Format
# Structure each question and answer using system, user and assistant roles
def to_messages(question, answer):
    return {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer},
        ]
    }

# Create the Hugging Face Dataset
# Convert all question-and-answer pairs into a structured dataset
full_dataset = Dataset.from_list([
    to_messages(question, answer)
    for question, answer in QA_PAIRS
])

# Split Training and Validation Data
# Divide the dataset into training and validation subsets using the fixed seed
split = full_dataset.train_test_split(
    test_size=0.1,
    seed=SEED
)

# Assign the two subsets for model training and evaluation
train_ds = split["train"]
eval_ds = split["test"]

# Display Dataset Information
# Print the total number of records and the sizes of both subsets
print("Total Q&A pairs :", len(full_dataset))
print("Training pairs  :", len(train_ds))
print("Validation pairs:", len(eval_ds))

# Display an example training record in readable JSON format
print("\nExample training record:")
print(json.dumps(train_ds[0], indent=2))

# Save the Dataset as JSON
# Export the original question-and-answer pairs to a JSON file
with open("computer_shop_dataset.json", "w", encoding="utf-8") as file:
    json.dump(
        [
            {"question": question, "answer": answer}
            for question, answer in QA_PAIRS
        ],
        file,
        indent=2,
        ensure_ascii=False
    )

# Confirm that the dataset has been saved successfully
print("\nDataset saved successfully!")
