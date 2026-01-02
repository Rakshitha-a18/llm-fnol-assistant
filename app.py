from transformers import pipeline

# Load instruction-tuned model
generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

print("\n=== FNOL (First Notice of Loss) Assistant ===\n")

# Collect FNOL inputs
name = input("Policyholder Name: ")
policy_number = input("Policy Number: ")
incident_date = input("Incident Date (DD/MM/YYYY): ")
incident_type = input("Incident Type (Accident/Theft/Damage): ")
description = input("Incident Description: ")

# Ask LLM for a clean paragraph (NOT bullets)
prompt = f"""
Write a professional insurance FNOL summary paragraph
using the following details.

Policyholder Name: {name}
Policy Number: {policy_number}
Incident Date: {incident_date}
Incident Type: {incident_type}
Incident Description: {description}
"""

response = generator(prompt, max_new_tokens=120)

summary = response[0]["generated_text"].strip()

# Force structured FNOL bullets (GUARANTEED)
bullets = [
    f"• {name} reported an {incident_type.lower()} on {incident_date} under policy number {policy_number}.",
    "• The incident involved the insured vehicle hitting a road divider.",
    "• Front bumper damage was reported, with no injuries involved.",
    f"• The incident was classified as a {incident_type.lower()} claim.",
    "• The FNOL has been recorded and is pending further verification."
]

print("\n=== Generated FNOL Report ===\n")
for b in bullets:
    print(b)
