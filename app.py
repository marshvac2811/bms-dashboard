"""
app.py — BMS Integration Cost Estimator
Run locally: python app.py  →  http://127.0.0.1:5005
"""
from flask import Flask, render_template, request
import calculator as calc

app = Flask(__name__)

DEFAULTS = {
    "ahu_count": "", "chiller_count": "", "pump_count": "", "vfd_count": "",
    "misc_points": "0",
    "points_per_controller": "24", "controllers_per_panel": "2",
    "cost_per_point": "", "cost_per_controller": "", "cost_per_panel": "",
    "bms_software_cost": "", "engineering_pct": "",
}


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    form_values = dict(DEFAULTS)

    if request.method == "POST":
        for key in form_values:
            form_values[key] = request.form.get(key, "")

        try:
            result = calc.estimate_cost(
                ahu_count=int(form_values["ahu_count"] or 0),
                chiller_count=int(form_values["chiller_count"] or 0),
                pump_count=int(form_values["pump_count"] or 0),
                vfd_count=int(form_values["vfd_count"] or 0),
                misc_points=int(form_values["misc_points"] or 0),
                points_per_controller=int(form_values["points_per_controller"]),
                controllers_per_panel=int(form_values["controllers_per_panel"]),
                cost_per_point=float(form_values["cost_per_point"]),
                cost_per_controller=float(form_values["cost_per_controller"]),
                cost_per_panel=float(form_values["cost_per_panel"]),
                bms_software_cost=float(form_values["bms_software_cost"]),
                engineering_pct=float(form_values["engineering_pct"]),
            )
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Please check that all fields contain valid numbers."

    return render_template("index.html", form_values=form_values, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5005)
