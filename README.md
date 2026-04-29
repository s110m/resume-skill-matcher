# 🧠 Resume–Job Skill Matcher

This project provides a pipeline to **match user skills with job descriptions** by:

* Cleaning job descriptions
* Extracting relevant skills
* Training a Word2Vec model
* Computing similarity between skills and jobs

---

## 🚀 Overview

Job descriptions are often noisy and inconsistent. This project:

* Cleans raw job descriptions
* Extracts meaningful skill information
* Trains embeddings using Word2Vec
* Matches user skills with relevant jobs

---

## 📁 Project Structure

```id="struct01"
project/
│── app/
│   └── app.py                # 🚀 Main entry point
│
│── data/
│   ├── job_descriptions.txt
│   ├── job_descriptions_2.txt
│   ├── skills.txt
│   └── skills_2.txt
│
│── models/
│   └── word2vec.model
│
│── src/
│   ├── matcher.py
│   ├── preprocess.py
│   └── train_word2vec.py
│
│── notebooks/
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash id="clone01"
git clone https://github.com/your-username/resume-skill-matcher.git
cd resume-skill-matcher
```

Create virtual environment (optional but recommended):

```bash id="venv01"
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

Install dependencies:

```bash id="install01"
pip install -r requirements.txt
```

---

## ▶️ How to Run (Main Entry Point)

The project runs using:

```bash id="run01"
python app/app.py
```

---

## 🔄 Typical Workflow

### 1️⃣ Prepare Data

Put your job descriptions in:

```id="data01"
data/job_descriptions.txt
```

Put your skills in:

```id="data02"
data/skills.txt
```

---

### 2️⃣ (Optional) Train Word2Vec Model

If you want to retrain embeddings:

```bash id="train01"
python src/train_word2vec.py
```

This will generate:

```id="model01"
models/word2vec.model
```

---

### 3️⃣ Run Matching

```bash id="match01"
streamlit run app/app.py
```

---

## 📊 Output

The system will:

* Match input skills to job descriptions
* Compute similarity scores
* Return the most relevant jobs

Example:

```id="output01"
Input Skills: ["python", "deep learning", "pytorch"]

Top Matches:
1. Machine Learning Engineer (Score: 0.89)
2. Deep Learning Engineer (Score: 0.85)
```

---

## 🧩 How It Works

### 1. Preprocessing (`src/preprocess.py`)

* Cleans job descriptions
* Removes noise

### 2. Embedding (`src/train_word2vec.py`)

* Trains Word2Vec model on job data

### 3. Matching (`src/matcher.py`)

* Computes similarity between:

  * user skills
  * job descriptions

### 4. App (`app/app.py`)

* Orchestrates the full pipeline
* Entry point for running the system

---

## 🎯 Use Cases

* Resume ↔ Job matching
* Skill gap analysis
* Job recommendation systems
* Career guidance tools

---

## 🔧 Customization

You can:

* Modify preprocessing in `preprocess.py`
* Improve matching logic in `matcher.py`
* Replace Word2Vec with BERT / embeddings

---

## 📌 Future Improvements

* 🔹 Use transformer embeddings (BERT, SentenceTransformers)
* 🔹 Add web interface (Streamlit / Flask)
* 🔹 Support multiple resumes
* 🔹 Add ranking visualization

---

## 👤 Author

Seyed Ali Mousavi
