import os
import matplotlib
matplotlib.use('Agg')

# AUTO CREATE STATIC FOLDER
if not os.path.exists("static"):
    os.makedirs("static")

from flask import Flask, render_template, request, send_file
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from model import train_model

from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Spacer
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

model = train_model()

@app.route('/')
def home():
    return render_template("index.html")


# 🔍 FRAUD PREDICTION
@app.route('/predict', methods=['POST'])
def predict():
    try:
        amount = float(request.form['amount'])
        time = float(request.form['time'])
        location = float(request.form['location'])
        device = float(request.form['device'])

        data = np.array([[amount, time, location, device]])

        prediction = model.predict(data)[0]
        prob = model.predict_proba(data)[0][1] * 100

        if prediction == 1:
            result = f"⚠️ Fraud Risk: {prob:.2f}%"
        else:
            result = f"✅ Safe (Risk: {prob:.2f}%)"

        return render_template("index.html", prediction_text=result)

    except Exception as e:
        return f"Error: {str(e)}"


# 📂 CSV UPLOAD + ANALYSIS
@app.route('/upload', methods=['POST'])
def upload():
    try:
        if 'file' not in request.files:
            return "No file uploaded"

        file = request.files['file']

        if file.filename == '':
            return "No selected file"

        df = pd.read_csv(file)
        df = df.dropna()

        required = ['amount', 'time', 'fraud']
        for col in required:
            if col not in df.columns:
                return f"Missing column: {col}"

        # 📊 GRAPHS
        df['amount'].plot(kind='bar')
        plt.savefig(os.path.join("static", "bar.png"))
        plt.clf()

        df['fraud'].value_counts().plot(kind='pie', autopct='%1.1f%%')
        plt.savefig(os.path.join("static", "pie.png"))
        plt.clf()

        df['amount'].plot()
        plt.savefig(os.path.join("static", "line.png"))
        plt.clf()

        df['amount'].plot(kind='hist')
        plt.savefig(os.path.join("static", "hist.png"))
        plt.clf()

        plt.scatter(df['time'], df['amount'])
        plt.savefig(os.path.join("static", "scatter.png"))
        plt.clf()

        # 🤖 CLUSTERING
        if len(df) >= 3:
            kmeans = KMeans(n_clusters=2, random_state=42)
            df['cluster'] = kmeans.fit_predict(df[['amount', 'time']])
        else:
            df['cluster'] = 0

        df.to_csv(os.path.join("static", "processed.csv"), index=False)

        return render_template("index.html", graph=True)

    except Exception as e:
        return f"Upload Error: {str(e)}"


# 📄 PDF REPORT WITH GRAPHS
@app.route('/download')
def download():
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Fraud Detection Report", styles['Title']))
    content.append(Spacer(1, 20))

    content.append(Paragraph("Analysis Results:", styles['Heading2']))
    content.append(Spacer(1, 20))

    graphs = ["bar.png", "pie.png", "line.png", "hist.png", "scatter.png"]

    for g in graphs:
        path = os.path.join("static", g)
        if os.path.exists(path):
            content.append(Paragraph(g, styles['Heading3']))
            content.append(Image(path, width=400, height=250))
            content.append(Spacer(1, 20))

    # 📊 DATA SUMMARY
    csv_path = os.path.join("static", "processed.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        total = len(df)
        fraud = df['fraud'].sum()

        content.append(Paragraph("Data Summary", styles['Heading2']))
        content.append(Paragraph(f"Total Transactions: {total}", styles['Normal']))
        content.append(Paragraph(f"Fraud Cases: {fraud}", styles['Normal']))

    doc.build(content)

    return send_file("report.pdf", as_attachment=True)


# 🤖 CHATBOT
@app.route('/chat', methods=['POST'])
def chat():
    msg = request.form['message']

    if "fraud" in msg.lower():
        reply = "Fraud is detected using machine learning."
    elif "risk" in msg.lower():
        reply = "Risk score shows fraud probability."
    else:
        reply = "I am your AI assistant."

    return {"reply": reply}


if __name__ == "__main__":
    app.run(debug=True)