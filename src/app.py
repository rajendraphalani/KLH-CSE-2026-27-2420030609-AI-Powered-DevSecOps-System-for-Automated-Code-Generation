from flask import Flask, render_template, request

app = Flask(__name__)


def generate_code(requirement):
    requirement = requirement.lower()

    if "add" in requirement or "addition" in requirement:
        return """def add_numbers(a, b):
    return a + b
"""

    elif "factorial" in requirement:
        return """def factorial(n):
    if n < 0:
        raise ValueError("Number must be non-negative")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result
"""

    elif "calculator" in requirement:
        return """def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError("Invalid operation")
"""

    else:
        return f"""# Requirement received:
# {requirement}

def generated_function():
    pass
"""


@app.route("/", methods=["GET", "POST"])
def home():
    generated_code = ""

    if request.method == "POST":
        requirement = request.form.get("requirement", "")
        generated_code = generate_code(requirement)

    return render_template(
        "index.html",
        generated_code=generated_code
    )


if __name__ == "__main__":
    app.run(debug=True)