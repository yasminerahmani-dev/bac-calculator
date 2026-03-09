# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        # Get form data
        stream = int(request.form.get("stream"))
        math = float(request.form.get("math", 0))
        physics = float(request.form.get("physics", 0))
        arabic = float(request.form.get("arabic", 0))
        french = float(request.form.get("french", 0))
        english = float(request.form.get("english", 0))
        science = float(request.form.get("science", 0))
        history_geography = float(request.form.get("history_geography", 0))
        islamic_education = float(request.form.get("islamic_education", 0))
        philosophy = float(request.form.get("philosophy", 0))
        sports = float(request.form.get("sports", 0))

        # Extra subjects depending on stream
        tech_math = float(request.form.get("tech_math", 0))
        second_language = float(request.form.get("second_language", 0))
        management = float(request.form.get("management", 0))
        law = float(request.form.get("law", 0))
        accounting = float(request.form.get("accounting", 0))

        # Calculate grade
        if stream == 1:
            grade = (math*7 + arabic*3 + french*2 + english*2 + physics*6 + science*2 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/29
        elif stream == 2:
            grade = (math*5 + arabic*3 + french*2 + english*2 + physics*5 + science*6 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/30
        elif stream == 3:
            grade = (math*6 + tech_math*7 + arabic*3 + french*2 + english*2 + physics*6 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/33
        elif stream == 4:
            grade = (math*2 + arabic*6 + french*3 + english*3 + history_geography*4 + islamic_education*2 + philosophy*6 + sports*1)/27
        elif stream == 5:
            grade = (arabic*5 + math*2 + second_language*4 + french*5 + english*5 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/28
        elif stream == 6:
            grade = (math*5 + arabic*3 + french*2 + english*2 + history_geography*4 + islamic_education*2 + philosophy*2 + sports*1 + management*5 + law*2 + accounting*6)/34

        # Determine result
        if grade >= 10:
            result = f"Congratulations! You passed the bac with a grade of {grade:.2f}"
        else:
            result = f"You failed the bac, but you can try again next year. Your grade: {grade:.2f}"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)