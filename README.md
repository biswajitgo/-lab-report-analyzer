# 🧪 AI Lab Report Analyzer

An AI-powered **Lab Report Analyzer** that helps users understand laboratory test results by extracting data from medical reports, identifying abnormal values, and providing easy-to-understand explanations and health insights.

The application combines **PDF text extraction, data normalization, rule-based analysis, knowledge retrieval, and LLM-powered explanations** in an interactive Streamlit interface.

> ⚠️ **Disclaimer:** This project is intended for educational and informational purposes only. It does not provide medical diagnosis or replace professional medical advice.

---

## 🚀 Features

* 📄 **Lab Report Upload**

  * Upload laboratory reports in PDF format.
  * Extract relevant text and laboratory values automatically.

* 🔍 **Lab Test Extraction**

  * Identifies test names, values, units, and reference ranges.
  * Normalizes extracted test names for consistent processing.

* 📊 **Abnormal Value Detection**

  * Compares laboratory values against reference ranges.
  * Classifies results as:

    * 🟢 Normal
    * 🟡 Low
    * 🔴 High

* 🧠 **AI-Powered Interpretation**

  * Generates simplified explanations of laboratory results.
  * Helps users understand what individual test results generally indicate.

* 📚 **Knowledge Base**

  * Uses a curated medical knowledge base for laboratory-test information.
  * Supports retrieval of relevant information during analysis.

* 🔎 **RAG-Based Analysis**

  * Retrieves relevant information from the knowledge base before generating explanations.
  * Helps ground AI responses in predefined reference information.

* 💬 **Interactive Health Assistant**

  * Allows users to ask questions about their uploaded laboratory results.
  * Provides contextual responses based on the analyzed report.

* 🥗 **Personalized Context**

  * Supports user-selected dietary preferences.
  * Allows additional health conditions to be considered while generating general recommendations.

* 📈 **Report Visualization**

  * Displays extracted laboratory values in a structured format.
  * Includes visual representation of abnormal and normal results.

---

## 🏗️ System Architecture

```text
                 ┌──────────────────────┐
                 │   User Lab Report    │
                 │        (PDF)         │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   PDF Text Extraction│
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Text Cleaning &      │
                 │ Normalization        │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Lab Test & Value     │
                 │ Extraction           │
                 └──────────┬───────────┘
                            │
                 ┌──────────┴───────────┐
                 ▼                      ▼
       ┌──────────────────┐    ┌──────────────────┐
       │ Reference Range  │    │ Knowledge Base   │
       │ Comparison       │    │ / Vector Store   │
       └────────┬─────────┘    └────────┬─────────┘
                │                       │
                └──────────┬────────────┘
                           ▼
                 ┌──────────────────────┐
                 │ RAG / AI Analysis    │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ User-Friendly        │
                 │ Health Insights      │
                 └──────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology               | Purpose                                    |
| ------------------------ | ------------------------------------------ |
| **Python**               | Core application development               |
| **Streamlit**            | Web application interface                  |
| **Pandas**               | Data processing and analysis               |
| **PyMuPDF / PDFPlumber** | PDF text extraction                        |
| **RapidFuzz**            | Fuzzy matching and test-name normalization |
| **LLM API**              | Natural-language interpretation            |
| **Vector Store**         | Knowledge retrieval                        |
| **RAG**                  | Context-grounded AI responses              |
| **Python-dotenv**        | Environment variable management            |

---

## 📂 Project Structure

```text
-lab-report-analyzer/
│
├── app.py                  # Main Streamlit application
│
├── core/
│   ├── chatbot.py          # Chatbot functionality
│   ├── chatbot_ai.py       # AI-powered chatbot logic
│   ├── extract_text.py     # PDF/text extraction
│   ├── interpret.py        # Report interpretation
│   ├── knowledge.py        # Medical knowledge base
│   ├── llm.py              # LLM integration
│   └── normalize.py        # Test-name/value normalization
│
├── data/
│   └── ...                 # Data and supporting resources
│
├── kb_docs/
│   └── ...                 # Knowledge-base documents
│
├── tools/
│   └── ...                 # Supporting utilities
│
├── vectorstore/
│   └── ...                 # Vector database / embeddings
│
├── demo_report.png         # Example/demo screenshot
│
├── requirements.txt        # Python dependencies
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/biswajitgo/-lab-report-analyzer.git
cd -lab-report-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

Replace the value with your own API key.

> 🔐 Never commit your `.env` file or API keys to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔄 How It Works

### Step 1 — Upload Report

The user uploads a laboratory report through the Streamlit interface.

### Step 2 — Extract Text

The application extracts readable text from the uploaded PDF.

### Step 3 — Normalize Data

Laboratory test names are cleaned and normalized so that different naming conventions can be recognized.

### Step 4 — Analyze Results

Extracted values are compared with available reference ranges and abnormal results are identified.

### Step 5 — Retrieve Knowledge

Relevant information is retrieved from the project's medical knowledge base.

### Step 6 — Generate AI Explanation

The retrieved information and extracted laboratory data are provided as context to the language model.

### Step 7 — Display Results

The application presents:

* Extracted laboratory values
* Normal/abnormal status
* Explanations
* General health insights
* Chat-based interaction

---

## 💡 Example Use Case

A user uploads a blood-test report containing values such as:

```text
Hemoglobin      11.4 g/dL
WBC             7,200 /µL
Platelets       250,000 /µL
Glucose         110 mg/dL
```

The system extracts these values, checks their status against available reference information, and presents the results in a structured format.

Users can then ask questions such as:

```text
What does my hemoglobin result mean?

Which values are outside the reference range?

What is the general significance of this test?

Can you explain my report in simple language?
```

---

## 🔐 Privacy & Security

Medical reports may contain sensitive personal information.

Therefore:

* Do not upload real patient reports containing unnecessary personal information.
* Never commit medical reports containing personally identifiable information.
* Never commit API keys or `.env` files.
* Use synthetic or anonymized reports when demonstrating the project publicly.

---

## 🎯 Project Objectives

The main objectives of this project are to:

1. Automate laboratory report data extraction.
2. Convert complex laboratory information into structured data.
3. Identify potentially abnormal laboratory values.
4. Provide understandable explanations using AI.
5. Combine traditional rule-based analysis with RAG.
6. Build an interactive healthcare-focused AI application.

---

## 🔮 Future Improvements

* 🖼️ OCR support for scanned/image-based reports
* 📑 Support for multiple laboratory report formats
* 📈 Long-term tracking of laboratory values
* 📊 Advanced trend visualization
* 🔐 User authentication and secure storage
* 🗄️ PostgreSQL-based report history
* 🤖 Improved medical-domain RAG pipeline
* 📱 Mobile-friendly interface
* 🐳 Docker deployment
* ☁️ Cloud deployment
* 📋 Export analyzed results as PDF
* 🧬 Support for additional biomarkers and health conditions

---

## ⚠️ Disclaimer

This application is a **student/educational project** designed to demonstrate document processing, data analysis, RAG, and AI-assisted interpretation.

It is **not a medical diagnostic system** and should not be used to make medical decisions. Laboratory results should always be interpreted in consultation with a qualified healthcare professional.

---

## 👨‍💻 Author

**Biswajit Gogoi**

B.Tech Computer Science & Engineering

GitHub:
https://github.com/biswajitgo

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

**Built with Python, Streamlit, RAG, and AI.**

```

This structure follows the kind of sections commonly used in strong medical-report analyzer repositories—features, architecture/how-it-works, setup, project structure, and safety disclaimers.

One important thing: **I would not claim OCR, PostgreSQL, OpenAI, or other technologies in the README unless they are actually implemented in this current repository.** Your current GitHub structure confirms the `core`, `data`, `kb_docs`, `tools`, and `vectorstore` components, so the README above is centered around those.

If you want, I can also make you a **more professional GitHub README with badges, screenshots, architecture diagram, demo GIF section, and a polished final-year-project presentation style**.
```
