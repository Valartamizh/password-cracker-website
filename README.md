# 🔐 CrackLite Pro - Advanced Password Security Laboratory

A professional-grade password security testing and analysis web application. Learn cybersecurity concepts through ethical password testing, strength analysis, and AI-powered password suggestions.

## ✨ Features

### 🔍 **Password Strength Analyzer**
- Comprehensive password complexity analysis
- Evaluates: length, uppercase, lowercase, digits, special characters
- Returns strength levels: **Weak | Medium | Strong**
- Real-time analysis with instant feedback

### 🤖 **AI-Powered Password Suggestions**
- Generates stronger password alternatives
- Maintains theme patterns from original password
- Applies advanced transformations (leet-speak, special chars)
- Provides detailed explanations for security improvements
- Theme detection: animals, tech, nature, sports, food, space

### ⚡ **Password Cracking Simulation** (Educational)
- **Dictionary Attack**: Tests against common password lists
- **Brute Force Cracking**: Attempts character combinations up to 5 length
- Performance tracking: Shows attack time in milliseconds
- Learn how attackers work (ethical education)

### 🎨 **Premium UI/UX**
- Dark/Light theme toggle
- Glass morphism effects
- Responsive design for all devices
- Beautiful gradients and animations
- Professional typography

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone/Download the project**
```bash
cd password-cracker-website
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Open in browser**
Navigate to: `http://localhost:5000`

---

## 📁 Project Structure

```
password-cracker-website/
│
├── app.py                          # Flask main application
├── ai_generator.py                 # AI password suggestion engine
├── cracker.py                      # Password cracking algorithms
├── strength_checker.py             # Password strength validator
├── requirements.txt                # Python dependencies
│
├── templates/
│   ├── index.html                 # Main landing page
│   └── result.html                # Results and analysis page
│
├── static/
│   ├── styles.css                 # Premium CSS styling
│   ├── charts.js                  # Chart visualization
│
├── sample_passwords/
│   └── common_passwords.txt       # Dictionary for dictionary attacks
│
├── README.md                       # This file
├── SETUP_AND_RUN.md               # Detailed setup guide
└── TODO.md                        # Development roadmap
```

---

## 🔌 API Endpoints

### **POST** `/check_strength`
Analyzes password strength and returns AI suggestions.
```
Content-Type: application/x-www-form-urlencoded
password=YourPassword123!
```
**Response:**
- Strength level (Weak/Medium/Strong)
- AI-powered suggestions if weak/medium
- Time taken for analysis

### **POST** `/ai_suggest`
API endpoint for AI password suggestions.
```json
{
  "password": "originalPassword",
  "num_suggestions": 3
}
```
**Response:**
```json
{
  "suggestions": [
    {
      "password": "SuggestedPass123!@",
      "strength": "Strong",
      "explanation": "Increased length and added special characters..."
    }
  ]
}
```

### **POST** `/crack_password`
Simulates password cracking attacks.
```
Content-Type: application/x-www-form-urlencoded
password=YourPassword123
```
**Response:**
- Cracking result (found/not found)
- Attack method used
- Time taken in milliseconds

---

## 💡 How It Works

### Password Strength Scoring
```
Score = length(>=8) + uppercase + lowercase + digit + special_char
├─ Score 5 → Strong ✅
├─ Score 3-4 → Medium ⚠️
└─ Score <3 → Weak ❌
```

### AI Suggestion Algorithm
1. **Analyze** - Extract themes and patterns from input
2. **Transform** - Apply security enhancements (capitalize, add special chars)
3. **Enhance** - Add random elements and leet-speak transformations
4. **Validate** - Ensure meets all security requirements
5. **Return** - Provide explanation for improvements

### Password Cracking Methods
1. **Dictionary Attack** - Checks against 1000+ common passwords
2. **Brute Force** - Tests all combinations up to 5 characters
   - Charset: a-z, A-Z, 0-9
   - Time complexity: O(n^m) where n=charset size, m=length

---

## 📊 Technologies Used

### Backend
- **Flask 3.0.3** - Web framework
- **Python 3.8+** - Programming language
- **Werkzeug 3.0.4** - WSGI utility library
- **Jinja2 3.1.6** - Template engine

### Frontend
- **Bootstrap 5.3.0** - CSS framework
- **Charts.js** - Data visualization
- **Vanilla JavaScript** - Interactivity
- **CSS3** - Advanced styling (gradients, animations, glass morphism)

---

## 🔒 Security & Educational Notice

### This is an Educational Tool
✅ **Safe to use** - All processing happens locally  
✅ **No data collection** - Nothing is stored or sent externally  
✅ **Learn security** - Understand real-world attack methods  

### Responsible Use
⚠️ **Only test** your own passwords  
⚠️ **Get permission** before security testing any system  
⚠️ **Follow laws** - Unauthorized hacking is illegal  
⚠️ **Educational purpose** - Use to learn, not to harm  

---

## 🛠️ Development

### Environment Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running in Production
```bash
# Disable debug mode (security)
python -c "from app import app; app.run(debug=False, host='0.0.0.0', port=5000)"
```

### Dependency List
- Flask==3.0.3
- Werkzeug==3.0.4
- Jinja2==3.1.6
- click==8.2.1
- itsdangerous==2.2.0
- MarkupSafe==3.0.2

---

## 🐛 Troubleshooting

### **Port 5000 Already In Use**
```bash
# Use a different port
python -c "from app import app; app.run(debug=True, port=8080)"
```

### **ModuleNotFoundError**
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Or use specific Python version
python3 -m pip install -r requirements.txt
```

### **Template Not Found Errors**
Make sure these directories exist:
- `templates/` with `index.html` and `result.html`
- `static/` with `styles.css` and `charts.js`
- `sample_passwords/` with `common_passwords.txt`

### **Slow Brute Force Response**
The brute force attack intentionally limits tries to 5-character passwords for speed. Don't try passwords longer than 5 characters with brute force.

---

## 📈 Performance

- **Password Analysis**: <10ms
- **AI Suggestions**: <50ms
- **Dictionary Attack**: <100ms (depends on dictionary size)
- **Brute Force (5 chars)**: 1-5 seconds
- **Page Load**: <1 second

---

## 🎯 Use Cases

1. **Personal Security** - Test your own password strength
2. **Educational** - Learn how password security works
3. **Training** - Teach others about cybersecurity
4. **Awareness** - Understand attack methods
5. **Research** - Experiment with password patterns

---

## 📝 License

This project is for educational purposes. Use responsibly and ethically.

---

## 👨‍💻 Author

Created as an educational cybersecurity tool.

**Last Updated:** August 2026

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review [SETUP_AND_RUN.md](SETUP_AND_RUN.md) for detailed setup
3. Check [TODO.md](TODO.md) for known issues and planned features

---

## 🚀 Quick Reference

| Task | Command |
|------|---------|
| Install | `pip install -r requirements.txt` |
| Run | `python app.py` |
| Test Syntax | `python -m py_compile *.py` |
| Change Port | `python -c "from app import app; app.run(debug=True, port=8080)"` |
| Open App | http://localhost:5000 |

---

**Your advanced password security laboratory is ready to use!** 🔐✨
