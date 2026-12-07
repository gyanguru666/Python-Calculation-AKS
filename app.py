from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>Python Web Calculator</title>
  <style>
    body { font-family: Arial, sans-serif; display: flex; justify-content: center; margin-top: 60px; background: #f4f6f8; }
    .box { background: #fff; padding: 24px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); width: 300px; }
    input, select, button { width: 100%; padding: 10px; margin: 8px 0; font-size: 16px; box-sizing: border-box; }
    button { background: #2563eb; color: #fff; border: none; border-radius: 6px; cursor: pointer; }
    .result { margin-top: 12px; font-size: 18px; font-weight: bold; color: #111827; }
  </style>
</head>
<body>
  <div class="box">
    <h2>Calculator</h2>
    <form method="POST" action="/calc">
      <input type="number" step="any" name="a" placeholder="First number" required />
      <select name="op">
        <option value="add">Add (+)</option>
        <option value="sub">Subtract (-)</option>
        <option value="mul">Multiply (*)</option>
        <option value="div">Divide (/)</option>
      </select>
      <input type="number" step="any" name="b" placeholder="Second number" required />
      <button type="submit">Calculate</button>
    </form>
    {% if result is not none %}
      <div class="result">Result: {{ result }}</div>
    {% endif %}
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML_PAGE, result=None)

@app.route("/calc", methods=["POST"])
def calc():
    a = float(request.form["a"])
    b = float(request.form["b"])
    op = request.form["op"]

    if op == "add":
        res = a + b
    elif op == "sub":
        res = a - b
    elif op == "mul":
        res = a * b
    elif op == "div":
        res = "Cannot divide by zero" if b == 0 else a / b
    else:
        res = "Invalid operation"

    return render_template_string(HTML_PAGE, result=res)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)