# 🏥 Medical Coding Automation with OpenAI

This project automates extraction of **key medical information** (age, recommended treatment) from clinical transcripts and maps them to the correct **ICD-10 codes**.

## 🚀 Features
- Extract structured data from unstructured transcripts
- Map treatments/procedures to ICD-10 codes
- Save results into CSV for further use
- Modular and testable codebase

## 📂 Project Structure
- `src/` → Core logic (extractor, ICD matcher, pipeline)
- `tests/` → Unit tests
- `data/` → Sample anonymized transcripts
- `.env.example` → Template for API key

## 🛠️ Setup
```bash
git clone https://github.com/yourusername/medical-coding-automation.git
cd medical-coding-automation
pip install -r requirements.txt
cp .env.example .env  # Add your OpenAI API key
```

## ▶️ Usage
```bash
python -m src.pipeline
Input: data/transcriptions.csv
Output: output.csv
```

## 🧪 Run Tests
```bash
pytest
```

⚠️ Disclaimer: This is a demo project using synthetic/anonymized data. Not for clinical use.
