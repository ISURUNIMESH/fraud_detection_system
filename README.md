# 💳 AI-Based Fraud Detection & Behavior Analysis System

🚀 **A real-world Data Science project combining Machine Learning, Web Development, and Data Visualization to detect fraudulent transactions and analyze user behavior.**

---

## 📌 Project Overview

This project is an **AI-powered fraud detection system** built using Python and Flask. It helps identify suspicious transactions and provides insights into user behavior through data analysis and visualization.

The system integrates:

* Machine Learning 🤖
* Data Science 📊
* Web Application 🌐

---

## 🚀 Key Features

### 🔍 Fraud Detection

* Uses **Random Forest Algorithm**
* Predicts fraud probability (Risk %)
* Classifies transactions as:

  * ✅ Safe
  * ⚠️ Fraud Risk

---

### 📂 CSV Upload & Data Analysis

* Upload transaction dataset
* Automatically:

  * Removes null values
  * Cleans data
  * Processes dataset

---

### 📊 Data Visualization

Automatically generates **5 types of graphs**:

* 📊 Bar Chart
* 🥧 Pie Chart
* 📈 Line Chart
* 📉 Histogram
* 🔵 Scatter Plot

---

### 🤖 User Behavior Analysis

* Uses **K-Means Clustering**
* Groups users into:

  * Normal Users
  * High-Risk Users
  * High-Value Users

---

### 📄 PDF Report Generation

* Generates **professional report**
* Includes:

  * Graphs 📊
  * Data summary 📋
  * Analysis results

---

### 💬 AI Chatbot

* Answers basic queries
* Helps users understand:

  * Fraud detection
  * Risk scores

---

## 🛠️ Technologies Used

| Category         | Tools/Technologies     |
| ---------------- | ---------------------- |
| Programming      | Python 🐍              |
| Web Framework    | Flask 🌐               |
| Data Analysis    | Pandas, NumPy          |
| Machine Learning | Scikit-learn 🤖        |
| Visualization    | Matplotlib, Seaborn 📊 |
| PDF Generation   | ReportLab              |
| Frontend         | HTML, CSS              |

---

## 📁 Project Structure

```
fraud_detection_system/
│
├── app.py                # Main Flask application
├── model.py             # Machine Learning model
├── preprocess.py        # Data preprocessing
├── data.csv             # Sample dataset
├── requirements.txt     # Dependencies
│
├── templates/
│   └── index.html       # Frontend UI
│
├── static/
│   ├── style.css        # Styling
│   └── (generated graphs)
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/fraud-detection-system.git
cd fraud-detection-system
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run Application

```bash
python app.py
```

---

### 4️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 🧪 How to Use

### 🔹 Fraud Prediction

1. Enter transaction details
2. Click **Predict**
3. View fraud risk (%)

---

### 🔹 Data Analysis

1. Upload CSV file
2. System will:

   * Clean data
   * Generate graphs
   * Perform clustering

---

### 🔹 Report Generation

1. Upload dataset
2. Click **Download PDF**
3. View full analysis report

---

### 🔹 Chatbot

* Ask questions like:

  * "What is fraud?"
  * "What is risk score?"

---

## 📊 Sample Dataset Format

```
amount,time,location,device,fraud
100,10,1,1,0
5000,23,2,2,1
200,15,1,1,0
7000,2,3,2,1
```

---

## 🎯 Project Objectives

* Detect fraudulent transactions using AI
* Improve digital transaction security
* Provide data-driven insights
* Enhance decision-making using analytics

---

## 🌟 Future Enhancements

* 🔐 User authentication system
* ☁️ Cloud deployment (AWS / Render)
* 📊 Advanced dashboard (Plotly / Power BI)
* 🧠 Deep Learning models
* 📡 Real-time fraud detection

---

## 👨‍💻 Author

**Your Name**
🎓 IT Student | 💡 Data Science Enthusiast

---

## 📌 Acknowledgements

* Scikit-learn documentation
* Flask framework
* Open-source data science community

---

## ⭐ Support

If you like this project:

👉 Give it a ⭐ on GitHub
👉 Share with others

---

## 📬 Contact

Feel free to connect for collaboration or feedback!
