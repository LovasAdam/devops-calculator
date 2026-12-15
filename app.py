from flask import Flask, render_template, request, jsonify
import math
app = Flask(__name__)

def calculate(a, b, op):
    if not all(math.isfinite(x) for x in (a,b)):
        raise ValueError('Csak véges számok használhatók.')
    if op == '+': return a+b
    if op == '-': return a-b
    if op == '*': return a*b
    if op == '/':
        if b == 0: raise ValueError('Nullával nem lehet osztani.')
        return a/b
    raise ValueError('Ismeretlen művelet.')

@app.route('/', methods=['GET','POST'])
def index():
    result = error = None
    if request.method == 'POST':
        try:
            result = calculate(float(request.form.get('a','')), float(request.form.get('b','')), request.form.get('op',''))
        except ValueError as exc:
            error = str(exc)
    return render_template('index.html', result=result, error=error)

@app.get('/health')
def health():
    return jsonify(status='ok')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
