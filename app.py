
from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():

    result = ""

    if request.method == "POST":

        a = float(request.form["a"])
        b = float(request.form["b"])
        op = request.form["op"]

        if op == "+":
            result = a + b

        elif op == "-":
            result = a - b

        elif op == "*":
            result = a * b

        elif op == "/" and b != 0:
            result = a / b

        else:
            result = "Invalid operation or division by zero"

    return """
    <h1>Cloud-Based Calculator</h1>

    <form method="post">

        <input type="number" step="any" name="a"
        placeholder="First number" required>

        <br><br>

        <input type="number" step="any" name="b"
        placeholder="Second number" required>

        <br><br>

        <select name="op">
            <option value="+">Addition (+)</option>
            <option value="-">Subtraction (-)</option>
            <option value="*">Multiplication (*)</option>
            <option value="/">Division (/)</option>
        </select>

        <br><br>

        <button type="submit">Calculate</button>

    </form>

    <h2>Result: """ + str(result) + """</h2>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
