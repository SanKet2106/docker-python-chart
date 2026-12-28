import os
from flask import Flask, request, render_template_string
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Docker Chart Generator</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #f2f4f8;
            padding: 40px;
        }
        .container {
            background: white;
            padding: 30px;
            max-width: 600px;
            margin: auto;
            border-radius: 12px;
        }
        input {
            width: 70px;
            padding: 10px;
            margin: 5px;
        }
        button {
            padding: 12px 25px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        img {
            max-width: 100%;
            margin-top: 20px;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Python Bar Chart Generator</h1>
    <p>Enter five values to generate a chart.</p>

    <form method="POST">
        {% for i in range(5) %}
            <input type="number" name="value{{i}}"
                   placeholder="Value {{i+1}}" required>
        {% endfor %}
        <br><br>
        <button type="submit">Generate Chart</button>
    </form>

    {% if chart %}
        <h2>Your Bar Chart</h2>
        <img src="data:image/png;base64,{{chart}}">
    {% endif %}

    {% if error %}
        <p style="color:red">{{error}}</p>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    chart = None
    error = None

    if request.method == "POST":
        try:
            values = [
                float(request.form[f"value{i}"])
                for i in range(5)
            ]

            plt.figure(figsize=(7, 4))
            plt.bar(
                ["Value 1", "Value 2", "Value 3",
                 "Value 4", "Value 5"],
                values
            )
            plt.title("My Bar Chart")
            plt.ylabel("Values")
            plt.tight_layout()

            image = io.BytesIO()
            plt.savefig(image, format="png")
            plt.close()
            image.seek(0)

            chart = base64.b64encode(
                image.getvalue()
            ).decode("utf-8")

        except (ValueError, KeyError):
            error = "Please enter five valid numbers."

    return render_template_string(
        HTML, chart=chart, error=error
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
