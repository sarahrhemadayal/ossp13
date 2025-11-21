# 🛡️ Security Operations Dashboard

**Simplified security toolkit with Streamlit web interface**

## 🚀 Quick Start

### 1. Install Dependencies

#### **Windows**

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### **Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### 2. Run the Dashboard

#### **Windows**

```bat
streamlit run app.py
```

#### **Linux / macOS**

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

---

## 📋 Features

### 🏠 Dashboard

* Real-time security metrics
* System health overview
* Resource usage charts
* Quick security score

### 🔍 System Checks

* Firewall status
* User account audit
* Disk space monitoring
* Memory usage tracking

### 📁 File Monitor

* File integrity monitoring
* SHA256 hash tracking
* Critical system files
* Real-time alerts

### ⚙️ Processes

* Top 20 processes by CPU
* Suspicious process detection
* Auto-refresh mode
* Resource usage tracking

### 🚨 IR Scenarios

* 4 incident response scenarios
* Interactive playbooks
* Step-by-step guidance
* Training mode

## 🎯 Usage

1. **Dashboard**: Overview of system security status
2. **System Checks**: Run comprehensive security scan
3. **File Monitor**: Check file integrity
4. **Processes**: Monitor running processes
5. **IR Scenarios**: Practice incident response

## 🔧 Customization

### Add Monitored Files

Edit `security_checks.py`:

```python
self.watched_files = [
    '/etc/passwd',
    '/your/custom/file'
]
```

### Add Suspicious Processes

Edit `security_checks.py`:

```python
self.suspicious_names = ['nc', 'netcat', 'your_tool']
```

### Add IR Scenarios

Edit `security_checks.py` in `IncidentScenarios` class.

## 📊 Key Features

* **Clean, modern Streamlit interface**
* **Interactive charts with Plotly**
* **Real-time monitoring**
* **Mobile-responsive design**
* **One-click operations**

## ⚠️ Security Notes

* Run with appropriate permissions
* Some checks require sudo/root
* For authorized systems only
* Test in development first

## 🛠️ Requirements

* Python 3.7+
* streamlit
* psutil
* pandas
* plotly

## 📁 Project Structure

```
security-dashboard/
├── app.py                 # Streamlit frontend (330 lines)
├── security_checks.py     # Security modules (192 lines)
├── requirements.txt       # Dependencies
└── README.md              # This file
```

## 🎨 UI Components

* **Sidebar Navigation**
* **Metrics Cards**
* **Interactive Charts**
* **Data Tables**
* **Alert Boxes**

## 🚀 Deployment

### Local Development

```bash
streamlit run app.py
```

### Production (with Streamlit Cloud)

1. Push to GitHub
2. Connect to Streamlit Cloud
3. Deploy automatically

### Docker (Optional)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

## 📈 Compared to Previous Version

| Feature       | Previous | This Version  |
| ------------- | -------- | ------------- |
| Lines of Code | 2,099    | 633           |
| Files         | 8        | 4             |
| UI            | CLI only | Web dashboard |
| Complexity    | High     | Simple        |
| Setup Time    | 10+ min  | 2 min         |

## 🎓 Learning Resources

* NIST SP 800-61
* CIS Benchmarks
* SANS Incident Handler's Handbook
* MITRE ATT&CK

## 📄 License

Educational and authorized security testing use only.