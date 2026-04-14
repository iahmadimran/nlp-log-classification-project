# Log Classification Project

An intelligent system that automatically categorizes log messages using a hybrid approach combining regex patterns, AI embeddings, and language models.

## 📌 About the Project

This project classifies system and application logs into multiple categories such as HTTP Status, Security Alerts, Errors, Notifications, and more. It uses a smart three-stage approach:

1. **Fast Pattern Matching** - Regex-based rules for quick classification
2. **AI Embeddings** - BERT model for semantic understanding
3. **Large Language Model** - Advanced classification for complex logs

The system intelligently chooses the best method for each log message, ensuring both speed and accuracy.

## 🏗️ How It Works

The system uses three classification methods in sequence, with each having a specific strength:

![Project Architecture](resources/arch.png)

**Classification Flow:**
- **Regex Classifier** - Quickly matches known patterns (fastest)
- **BERT Classifier** - Uses AI to understand log meaning (medium speed)
- **LLM Classifier** - Asks an AI assistant for complex cases (thorough)

Each method acts as a fallback if the previous one is unsure, ensuring accurate classifications.

## 📁 Project Structure

```
log_classification_project/
├── main.py                 # Entry point for running the classifier
├── classify.py             # Main classification logic
├── processor_regex.py      # Regex-based classifier
├── processor_bert.py       # AI embedding classifier
├── processor_llm.py        # Language model classifier
├── requirements.txt        # Dependencies
├── .env                    # Configuration (API keys)
├── model/
│   └── log_classifier.joblib    # Pre-trained AI model
├── training/
│   └── training.ipynb           # Model training notebook
└── resources/
    ├── arch.png            # Architecture diagram
    └── test.csv            # Sample test data
```

## � Quick Start - Project Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone/Download the project**
   ```bash
   cd log_classification_project
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

   On Windows:
   ```bash
   venv\Scripts\activate
   ```

   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment file**
   - Create a `.env` file in the project root
   - Add: `GROQ_API_KEY=your_api_key_here`
   - Get a free API key from [https://console.groq.com](https://console.groq.com)

5. **Run the classifier**
   ```bash
   python classify.py
   ```

The system will automatically classify logs from the test data and save results to `resources/output.csv`

## Key Features

- **Multiple Classification Methods**: Regex patterns, AI embeddings, and language models
- **Intelligent Fallback**: Automatically chooses the best method for each log
- **Fast Processing**: Regex for quick matches, AI models for complex cases
- **Easy to Use**: Simple setup and ready-to-run examples
- **Extensible**: Easy to add new patterns or retrain models

## Technologies Used

- **Python** - Main language
- **Pandas** - Data handling
- **BERT** - AI embeddings via `sentence-transformers`
- **Scikit-learn** - Machine learning
- **Groq API** - Large language model access

## Contact

For questions about this project, feel free to reach out!. My linkedin: [https://linkedin.com/in/iahmadimran](https://linkedin.com/in/iahmadimran)


---

**Last Updated**: April 13, 2026
