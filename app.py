from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    df = pd.read_csv("data/students.csv")

    # Add total column
    df["Total"] = df["Maths"] + df["Science"] + df["English"]

    students = df.to_dict(orient="records")

    total_students = len(df)
    class_average = round(df["Total"].mean(), 2)
    topper = df.loc[df["Total"].idxmax()]["Name"]

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        class_average=class_average,
        topper=topper
    )

if __name__ == "__main__":
    app.run(debug=True)