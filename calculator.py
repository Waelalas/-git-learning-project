from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>AWS Cloud Calculator</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 50px; background-color: #f4f4f9; }
        .calc-box { display: inline-block; padding: 20px; border: 2px solid #232f3e; border-radius: 10px; background: white; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        input { padding: 10px; margin: 5px; width: 80px; border-radius: 5px; border: 1px solid #ccc; }
        button { padding: 10px 20px; background-color: #ff9900; border: none; border-radius: 5px; cursor: pointer; color: white; font-weight: bold; }
        h1 { color: #232f3e; }
        .result { font-size: 24px; color: #28a745; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="calc-box">
        <h1>?? AWS Cloud Calculator</h1>
        <form method="POST">
            <input type="number" name="num1" step="any" required placeholder="Number 1">
            <span> + </span>
            <input type="number" name="num2" step="any" required placeholder="Number 2">
            <br><br>
            <button type="submit">Calculate Now</button>
        </form>
        {% if result is not none %}
            <div class="result">Result: {{ result }}</div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        try:
            n1 = float(request.form.get('num1'))
            n2 = float(request.form.get('num2'))
            result = n1 + n2
        except:
            result = "Error"
    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == '__main__':
    app.run()
