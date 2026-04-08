# Phishing URL Detection System

A final year project built with Django and machine learning to detect whether a URL is safe or phishing. The system supports user interaction through a web interface, single-URL prediction, model training/testing workflows, and comparison of Logistic Regression and Multinomial Naive Bayes models.

## Overview

Phishing attacks often rely on deceptive URLs to trick users into sharing sensitive information. This project provides a web-based phishing URL detection platform where users can:

- check a single URL for phishing risk
- compare predictions from two machine learning models
- upload training and testing datasets
- train and evaluate models through the web application
- review performance metrics such as accuracy, precision, recall, F1-score, and confusion matrix values

## Features

- Django-based web application
- User registration and login
- Single URL phishing prediction
- Manual model selection between Logistic Regression and Naive Bayes
- Upload-based training and testing pipeline
- Stored evaluation reports and confusion matrices
- SQLite-backed persistence

## Technologies Used

- Python
- Django
- scikit-learn
- pandas
- numpy
- imbalanced-learn
- joblib
- geopy
- SQLite
- HTML, CSS, Bootstrap

## Project Structure

```text
Url/
|-- Base/                      # Main Django app
|   |-- views.py              # Request handling and application flow
|   |-- Utils.py              # ML training, testing, and prediction logic
|   |-- models.py             # Database models for metrics and selections
|   |-- templates/            # HTML templates
|   |-- static/               # Static assets
|-- Url/                       # Django project settings
|   |-- settings.py
|   |-- urls.py
|-- files/                     # Vectorizer and related model files
|-- LogisticRegressionModel/   # Trained Logistic Regression model
|-- NaiveBayesModel/           # Trained Naive Bayes model
|-- uploads/                   # Uploaded training files
|-- testfiles/                 # Uploaded testing files
|-- manage.py
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

### 2. Create and activate a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### Windows CMD

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
pip install django pandas numpy scikit-learn nltk geopy imbalanced-learn joblib
```

### 4. Run database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

### 6. Open in browser

```text
http://127.0.0.1:8000/
```

## Methodology

The system uses a machine learning approach to classify URLs as safe or unsafe:

1. URLs are transformed into feature vectors using a stored vectorizer.
2. Logistic Regression and Naive Bayes models are used for classification.
3. Uploaded datasets can be used to retrain and test the models.
4. The application stores evaluation metrics for later analysis.

## Evaluation Metrics

The project tracks:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These metrics help compare the performance of both machine learning models.

## Academic Relevance

This project combines:

- cybersecurity
- machine learning
- web development
- user-centered software design

It is suitable as a final year project because it addresses a real-world security problem and demonstrates both practical implementation and model-based analysis.

## Future Improvements

- Add more advanced models such as Random Forest, SVM, or deep learning methods
- Use real-time URL feature extraction
- Add API support for browser extensions or external tools
- Improve UI and dashboard visualization
- Add automated tests and better deployment support
- Move secrets and configuration into environment variables

## Limitations

- Current setup uses local files and SQLite for storage
- Model quality depends on the uploaded dataset
- The project is designed primarily as a research and educational prototype

## Author

Final Year Project by `YOUR_NAME`

## License

This project is for academic and educational use.
