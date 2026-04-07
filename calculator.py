from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
        <h2>حاسبة العمر السحابية</h2>
        <form action="/calculate" method="post">
            الاسم: <input type="text" name="name"><br><br>
            العمر بالسنوات: <input type="number" name="age"><br><br>
            <input type="submit" value="احسب الآن">
        </form>
    '''

@app.route('/calculate', methods=['post'])
def calculate():
    name = request.form.get('name')
    age = int(request.form.get('age'))
    days = age * 365
    return f"<h3>أهلاً {name}، لقد عشت حوالي {days:,} يوم!</h3> <a href='/'>عودة</a>"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
