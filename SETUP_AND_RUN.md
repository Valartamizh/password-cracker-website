# 🔐 Password Cracker Website - Setup & Run Guide

## Issues Fixed ✅

### 1. **ai_generator.py - Incomplete Implementation**
   - **Problem**: Missing `generate_ai_suggestions()` function and global instance
   - **Solution**: Added the function wrapper and global AIPasswordGenerator instance
   - **Impact**: AI password suggestions now work properly

### 2. **requirements.txt - Encoding & Bloat**
   - **Problem**: File had UTF-16 encoding and contained 80+ unnecessary packages (TensorFlow, Keras, scikit-learn, etc.)
   - **Solution**: Simplified to only 6 essential Flask dependencies
   - **New Dependencies**:
     - Flask==3.0.3
     - Werkzeug==3.0.4
     - Jinja2==3.1.6
     - click==8.2.1
     - itsdangerous==2.2.0
     - MarkupSafe==3.0.2

### 3. **Type Annotation**
   - **Problem**: Used lowercase `any` instead of `Any`
   - **Solution**: Added type ignore comment for compatibility

---

## How to Run 🚀

### Prerequisites
- Python 3.8+ installed
- pip package manager

### Step 1: Install Dependencies
```bash
cd "c:\Users\valar\Downloads\New folder\password-cracker-website"
pip install -r requirements.txt
```

### Step 2: Run the Flask App
```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 3: Open in Browser
- Navigate to: **http://localhost:5000**
- Or: **http://127.0.0.1:5000**

---

## Features 🎯

### 1. **Password Strength Checker**
   - Analyzes passwords for complexity
   - Returns: Weak, Medium, or Strong
   - Criteria: Length, uppercase, lowercase, digits, special chars

### 2. **AI-Enhanced Suggestions**
   - Generates better passwords based on your input
   - Maintains user themes while improving security
   - Shows explanations for why suggestions are better

### 3. **Password Cracking Simulation** (Educational)
   - **Dictionary Attack**: Checks against common_passwords.txt
   - **Brute Force**: Tries combinations up to 5 characters
   - Shows time taken for educational purposes

---

## Project Structure 📁

```
password-cracker-website/
├── app.py                    # Main Flask application
├── cracker.py               # Password cracking algorithms
├── ai_generator.py          # AI password suggestions engine
├── strength_checker.py       # Password strength validator
├── requirements.txt         # Python dependencies (SIMPLIFIED)
├── SETUP_AND_RUN.md        # This file
├── TODO.md                  # Development roadmap
├── sample_passwords/
│   └── common_passwords.txt # Dictionary for dictionary attack
├── static/
│   ├── styles.css          # Premium styling
│   └── charts.js           # Chart visualization
└── templates/
    ├── index.html          # Main page
    └── result.html         # Results page
```

---

## Endpoints 🔌

### POST /check_strength
Check password strength and get AI suggestions
- **Input**: password (form data)
- **Returns**: Strength level + AI suggestions (if weak/medium)

### POST /ai_suggest
Get AI password suggestions via API
- **Input**: JSON `{'password': '...', 'num_suggestions': 3}`
- **Returns**: JSON with suggested passwords

### POST /crack_password
Simulate password cracking
- **Input**: password (form data)
- **Returns**: Dictionary or Brute Force result + time taken

---

## Troubleshooting 🔧

### Port 5000 already in use?
```bash
# Use a different port
python -c "from app import app; app.run(debug=True, port=8080)"
```

### Module not found errors?
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### No templates folder?
The `/static` and `/templates` folders must exist:
- Create missing folders if needed
- Ensure HTML/CSS/JS files are in correct locations

---

## Development Notes 📝

- **Debug Mode**: Currently enabled (app.run(debug=True))
- **AI Suggestions**: Uses theme-based generation with leet-speak transformation
- **Brute Force Limit**: Only tries up to 5-character passwords for speed
- **Dictionary**: Update `sample_passwords/common_passwords.txt` for better results

---

## Security Notice ⚠️

This is an **educational tool** for understanding password security:
- ✅ Safe to use locally
- ✅ Good for learning cybersecurity concepts
- ⚠️ Never test on systems you don't own
- ⚠️ Always get permission before security testing

---

**All systems go! Your app is ready to run.** 🎉
