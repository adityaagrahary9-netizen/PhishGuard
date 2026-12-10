# 🛡️ PhishGuard – URL Risk Analyzer

PhishGuard is a web-based URL risk analysis tool built using Python and Flask. It evaluates URLs using heuristic-based checks and provides a risk score along with indicators that may suggest suspicious activity.

## 🚀 Features

- URL risk scoring using heuristic analysis
- Detection of potentially suspicious URL patterns
- Checks for HTTP usage, IP-based hosts, unusual URL length, suspicious keywords, and other indicators
- Simple and interactive web dashboard
- Scan history stored using SQLite
- REST API endpoint for URL analysis
- Lightweight Flask backend

## 🛠️ Tech Stack

- **Language:** Python
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Tools:** Git, GitHub, IntelliJ IDEA

## 📂 Project Structure

```text
PhishGuard/
├── analyzer.py
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adityaagrahary9-netizen/PhishGuard.git
cd PhishGuard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install Flask

```bash
pip install flask
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in browser

Visit:

http://127.0.0.1:5000

## 🔍 How It Works

1. User enters a URL in the dashboard.
2. The application analyzes selected URL characteristics.
3. Heuristic rules assign risk indicators and a score.
4. Results are displayed on the dashboard.
5. Scan history is stored in SQLite.

## ⚠️ Disclaimer

PhishGuard is an educational project and uses heuristic-based URL analysis. It does not guarantee detection of all phishing websites and should not be considered a replacement for professional security solutions.

## 👨‍💻 Author

**Aditya Agrahary**

B.Tech – Cyber Security

GitHub: [adityaagrahary9-netizen](https://github.com/adityaagrahary9-netizen)

---

⭐ If you find this project interesting, feel free to explore the repository.
