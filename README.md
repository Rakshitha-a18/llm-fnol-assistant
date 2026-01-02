# LLM-Based FNOL Assistant

## Problem Statement
The First Notice of Loss (FNOL) process is the initial step in insurance claims
where customers report incidents. Manual FNOL intake is time-consuming and
error-prone.

## Solution
This project implements an LLM-based FNOL assistant that collects claim details
and automatically generates a structured FNOL report using a language model.

## Technologies Used
- Python
- HuggingFace Transformers
- Large Language Model (GPT-based)

## How to Run
1. Install dependencies:
   pip install -r requirements.txt
2. Run the application:
   python app.py
3. Enter claim details when prompted.

## Outcome
The assistant generates a professional FNOL report, demonstrating how LLMs can
improve efficiency in insurance claim intake.

## Sample Output
A sample FNOL report is provided in `sample_output.txt` for reference.

The system uses prompt engineering and repetition control techniques
to ensure concise and non-redundant FNOL report generation.
