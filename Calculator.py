from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Simple Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 400px;
            margin: 100px auto;
            padding: 20px;
            text-align: center;
            background-color: #f0f0f0;
        }
        .calculator {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        input[type="number"] {
            width: 80px;
            padding: 10px;
            margin: 5px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
        }
        select, button {
            padding: 10px 20px;
            margin: 5px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            background: #4CAF50;
            color: white;
            cursor: pointer;
        }
        select {
            background: white;
            color: #333;
        }
        button:hover {
            background: #45a049;
        }
        .result {
            margin-top: 20px;
            font-size: 24px;
            font-weight: bold;
            color: #333;
            min-height: 30px;
        }
        .error {
            color: #f44336;
        }
    </style>
</head>
<body>
    <div class="calculator">
        <h1>🧮 Calculator</h1>
        <form method="POST">
            <input type="number" name="num1" placeholder="Number 1" step="any" required>
            <select name="operation" required>
                <option value="">Select Operation</option>
                <option value="+">+</option>
                <option value="-">-</option>
                <option value="*">×</option>
                <option value="/">÷</option>
                <option value="**">^ (Power)</option>
            </select>
            <input type="number" name="num2" placeholder="Number 2" step="any" required>
            <br>
            <button type="submit">Calculate</button>
        </form>
        
        {% if result is not none %}
            <div class="result {% if error %}error{% endif %}">
                {% if error %}
                    {{ error }}
                {% else %}
                    {{ num1 }} {{ operation }} {{ num2 }} = {{ result }}
                {% endif %}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operation = request.form['operation']
            
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    error = "Error: Division by zero!"
                else:
                    result = num1 / num2
            elif operation == '**':
                result = num1 ** num2
            
        except ValueError:
            error = "Error: Please enter valid numbers!"
    
    return render_template_string(HTML_TEMPLATE, 
                                result=result, 
                                error=error,
                                num1=request.form.get('num1', '') if request.method == 'POST' else '',
                                num2=request.form.get('num2', '') if request.method == 'POST' else '',
                                operation=request.form.get('operation', '') if request.method == 'POST' else '')

if __name__ == '__main__':
    print("🚀 Starting calculator on http://localhost:5000")
    print("Press Ctrl+C to stop")
    app.run(debug=True, host='localhost', port=5000)