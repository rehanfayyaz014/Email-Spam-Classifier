# Spam Email Detector

A machine learning-powered web application that classifies emails as spam or legitimate using a Naive Bayes classifier built with scikit-learn.

## Overview

This project provides a simple Flask-based interface to detect spam emails. It uses TF-IDF vectorization and a Multinomial Naive Bayes classifier trained on a labeled email dataset to make predictions.

## Features

- **Real-time Classification**: Submit email text and get instant spam/not-spam predictions
- **Automatic Model Training**: Trains the model on first run if model files don't exist
- **Web Interface**: User-friendly Flask web application
- **Pre-trained Models**: Supports loading pre-trained vectorizer and model files
- **Error Handling**: Graceful error messages for failed predictions

## Project Structure

```
.
├── app.py                 # Main Flask application
├── mail.ipynb            # Jupyter notebook for data exploration & model development
├── spam.csv              # Dataset containing labeled emails
├── requirements.txt      # Python dependencies
├── model/                # Directory for storing trained model files
│   ├── model.pkl        # Trained Naive Bayes classifier
│   └── vectorizer.pkl   # Fitted TF-IDF vectorizer
├── static/              # Static assets
│   └── style.css       # CSS styling for web interface
└── templates/           # HTML templates
    └── index.html      # Main web interface
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "f:\Practice Projects of Ml\Spam Email"
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1  # On Windows PowerShell
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Web Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to**
   ```
   http://localhost:5000
   ```

3. **Enter email text** in the input field and click "Check Email" to classify it

### First Run

On the first run, the application will:
1. Load the spam dataset from `spam.csv`
2. Train the TF-IDF vectorizer and Naive Bayes model
3. Save the trained models to the `model/` directory for future use

Subsequent runs will load the pre-trained models from disk for faster startup.

## Dataset

The project uses the `spam.csv` dataset containing:
- **Column v1**: Email label (Ham or Spam)
- **Column v2**: Email text content

The data is preprocessed to:
- Rename columns to "label" and "text"
- Encode labels (0 for legitimate, 1 for spam)
- Handle missing values

## Model Details

### Vectorizer: TF-IDF
- **stop_words**: English stop words are filtered
- **ngram_range**: Uses unigrams and bigrams (1, 2)
- **max_df**: Maximum document frequency set to 0.95

### Classifier: Multinomial Naive Bayes
- Simple probabilistic classifier based on Bayes' theorem
- Effective for text classification tasks

## Technologies Used

- **Flask**: Web framework for the application
- **scikit-learn**: Machine learning library
- **pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Gunicorn**: Production-grade application server

## Files Description

| File | Purpose |
|------|---------|
| `app.py` | Flask application with model training and prediction routes |
| `mail.ipynb` | Jupyter notebook for exploratory data analysis and model development |
| `spam.csv` | Training dataset with labeled emails |
| `requirements.txt` | List of Python package dependencies |
| `templates/index.html` | HTML template for web interface |
| `static/style.css` | CSS styling for the web application |

## API Endpoints

### GET/POST `/`
- **Methods**: GET, POST
- **Description**: Main page with email classification form
- **POST Parameters**: 
  - `email_text`: The email body to classify
- **Response**: Renders `index.html` with prediction result

## Prediction Results

- **✅ Not Spam**: Email is classified as legitimate
- **❌ Spam**: Email is classified as spam
- **Error Message**: Displayed if prediction fails

## Error Handling

The application handles the following scenarios:
- Missing `spam.csv` file: Error message during model preparation
- Empty email input: User is prompted to enter email text
- Prediction errors: Specific error messages are displayed

## Future Improvements

- Add model evaluation metrics (accuracy, precision, recall, F1-score)
- Implement cross-validation for better model assessment
- Support for additional classification models (SVM, Random Forest, etc.)
- Batch email classification
- Model retraining functionality through the web interface
- User authentication and email history tracking

## Requirements

```
Flask>=2.0
pandas>=1.0
scikit-learn>=1.0
numpy>=1.18
gunicorn
```

## License

This project is open source and available for educational purposes.

## Notes

- The model is trained on the first run, which may take a few seconds
- Model files are cached in the `model/` directory for faster subsequent loads
- The application runs on `0.0.0.0:5000` for local development (debug mode enabled)
- For production deployment, consider disabling debug mode and using Gunicorn

## Support

For issues or questions, ensure that:
1. All dependencies are correctly installed
2. The `spam.csv` file is present in the project root
3. The `model/` directory exists and is writable
4. Python version is 3.7 or higher
