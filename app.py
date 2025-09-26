from flask import Flask, render_template, request, jsonify # type: ignore
from cracker import dictionary_crack, brute_force_crack
from ai_generator import generate_ai_suggestions

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check_strength', methods=['POST'])
def check_strength_route():
    password = request.form['password']
    strength = check_strength(password)

    # Generate AI suggestions if password is weak or medium
    ai_suggestions = []
    if strength in ["Weak", "Medium"]:
        ai_suggestions = generate_ai_suggestions(password, 3)

    return render_template('result.html',
                         result=f"Strength: {strength}",
                         method="AI-Enhanced Strength Checker",
                         time_taken=0,
                         ai_suggestions=ai_suggestions)

@app.route('/ai_suggest', methods=['POST'])
def ai_suggest_route():
    """API endpoint for AI password suggestions"""
    data = request.get_json()
    original_password = data.get('password', '')
    num_suggestions = data.get('num_suggestions', 3)

    if not original_password:
        return jsonify({'error': 'Password is required'}), 400

    suggestions = generate_ai_suggestions(original_password, num_suggestions)
    return jsonify({'suggestions': suggestions})

@app.route('/crack_password', methods=['POST'])
def crack_password_route():
    password = request.form['password']
    result_data = dictionary_crack(password)
    if result_data['result'] == "Not found":
        result_data = brute_force_crack(password)
    return render_template(
        'result.html',
        result=f"Cracked: {result_data['result']}",
        method=result_data['method'],
        time_taken=result_data['time_taken']
    )

def check_strength(password):
    import re
    length = len(password) >= 8
    upper = re.search(r'[A-Z]', password)
    lower = re.search(r'[a-z]', password)
    digit = re.search(r'\d', password)
    special = re.search(r'[!@#$%^&*(),.?":{}|<>]', password)
    score = sum([length, bool(upper), bool(lower), bool(digit), bool(special)])
    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Medium"
    else:
        return "Weak"

if __name__ == '__main__':
    app.run(debug=True)
