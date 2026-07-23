from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('username', '').strip()
    message = request.form.get('user_message', '').strip()

    if not name or not message:
        return redirect(url_for('index'))

    return redirect(url_for('result', username=name, user_message=message))


@app.route('/result', methods=['GET'])
def result():
    return render_template('result.html')


if __name__ == '__main__':
    app.run(debug=True)