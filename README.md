# DecodeLabs Internship Projects 🚀

My hands-on work, daily progress, and project builds as an AI Engineering intern at **DecodeLabs**.

---

## 🤖 Projects

### Project 01: Rule-Based AI Chatbot

A Python-based **Rule-Based AI Chatbot** that processes user inputs and matches them against predefined rules to deliver instant, automated responses.

#### 🌟 Features
- **Input Normalization**: Trims leading/trailing whitespace and converts user input to lowercase for reliable pattern matching.
- **Predefined Knowledge Base**: Uses a key-value rule set to answer greetings, basic facts (e.g., AI, Python, science), and simple math queries.
- **Smart Fallback Handling**: Automatically handles unknown queries with a default fallback response ("I do not understand").
- **Interactive CLI Session**: Continuous terminal conversation loop that runs smoothly until triggered to close via `exit` or `bye`.

#### 📌 Current Status & Execution
- **Current Status**: Terminal / CLI Application (`chatbot.py`)
- **Run Command**:
  ```bash
  python 01_Project_Rule_Based_AI_Chatbot/chatbot.py
  ```

### Project 02: Titanic Survival Prediction

A machine learning project that predicts passenger survival on the Titanic using **Logistic Regression** and robust data preprocessing pipelines.

#### 🌟 Features
- **Exploratory Data Analysis (EDA)**: Thorough analysis of dataset structure, missing values, and visual outlier detection using Seaborn boxplots.
- **Robust Preprocessing Pipeline**: Built using Scikit-Learn's `Pipeline` and `ColumnTransformer`:
  - **Numerical Features**: Median imputation (`SimpleImputer`) and scaling (`StandardScaler`) for numerical variables.
  - **Categorical Features**: Mode imputation (`SimpleImputer`) and One-Hot Encoding (`OneHotEncoder`).
- **Model Training**: Trained a **Logistic Regression** classifier on the preprocessed dataset.
- **Model Evaluation**: Comprehensive evaluation using accuracy, confusion matrix, precision, recall, and F1-score.

#### 📊 Results
- **Accuracy**: `82.17%`
- **Confusion Matrix**:
  - True Negatives (TN): 78 | False Positives (FP): 10
  - False Negatives (FN): 18 | True Positives (TP): 51
- **Classification Report**:
  - **Survived (Class 1)**: Precision: `0.84`, Recall: `0.74`, F1-score: `0.78`
  - **Not Survived (Class 0)**: Precision: `0.81`, Recall: `0.89`, F1-score: `0.85`

#### 📌 Current Status & Execution
- **Current Status**: Jupyter Notebook (`titanic_survival_prediction_model.ipynb`)
- **Execution**: Open the notebook in VS Code or Jupyter, select the virtual environment (`.venv`) as the kernel, and run all cells.

---

## 🛠️ Setup & Environment

### 1. Create & Activate Virtual Environment

**Create Environment:**
```bash
python -m venv venv
```

**Activate Environment (Windows PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```
*(For Command Prompt: `venv\Scripts\activate.bat` | For Linux/macOS: `source venv/bin/activate`)*

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 📁 Repository Structure

```text
DecodeLabs-Internship/
├── 01_Project_Rule_Based_AI_Chatbot/
│   └── chatbot.py
├── 02_Project_Titanic_Survival_Prediction/
│   └── titanic_survival_prediction_model.ipynb
├── requirements.txt
└── README.md
```

---

## 👨‍💻 Author
**Syed Ali Mehdi Bukhari**  
*AI Engineering Intern @ DecodeLabs*
