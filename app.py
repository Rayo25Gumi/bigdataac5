from flask import Flask, request, render_template
from world import buildCountryList, getCountryData

app = Flask(__name__)

buildCountryList()

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        country_name = request.form.get("country")
        data = getCountryData(country_name)

        if data:
            result = data    
        else:
            error = "Pais no encontrado"

    return render_template("index.html", result=result, error=error)


app.run(debug=True)