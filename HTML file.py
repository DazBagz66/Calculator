import flask as f

app = f.Flask(__name__)


@app.route('/')
def home():
    return f.render_template('Index.html')

@app.route('/action', methods = ['POST'])
def action():
    number1 = float(f.request.form['number1'])
    number2 = float(f.request.form['number2'])
    operation = f.request.form['operation']

    if operation == 'Add':
        result = number1 + number2
    elif operation == 'Subtract':
        result = number1 - number2
    elif operation == 'Multiply':
        result = number1 * number2
    elif operation == 'Divide':
        result = number1 / number2
    else:
        result = 'Неверное значение'

    return f.render_template('Index.html', result = result)


if __name__ == '__main__':
    app.run(debug=True)


