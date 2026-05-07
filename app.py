from flask import Flask, request, render_template
from graph import review_app
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    code = request.form["code"]
    
    result = review_app.invoke({
        "code": code,
        "bugs": "",
        "fix": "",
        "review": "",
        "iterations": 0
    })
    
    return render_template("result.html", 
                         bugs=result["bugs"],
                         fix=result["fix"],
                         review=result["review"])

if __name__ == "__main__":
    app.run(debug=True)