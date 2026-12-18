
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from pathlib import Path
from datetime import datetime
from export import export_to_excel
from history import save_search_history

app = Flask(__name__)
app.secret_key = "leadfinder-development-key"

USE_LIVE_API = False


def get_sample_businesses(category, location, limit):
    return [
        {
            "displayName": {
                "text": f"Sample {category.title()} Business {index}"
            },
            "formattedAddress": f"Example location: {location}",
            "nationalPhoneNumber": "Not available",
            "websiteUri": "Not available"
        }
        for index in range(1, limit + 1)
    ]


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():
    category = request.form.get("category", "").strip()
    location = request.form.get("location", "").strip()

    try:
        limit = int(request.form.get("limit", 10))
    except ValueError:
        flash("Please enter a valid number of results.", "error")
        return redirect(url_for("dashboard"))

    if not category or not location:
        flash("Please enter both a category and location.", "error")
        return redirect(url_for("dashboard"))

    if not 1 <= limit <= 20:
        flash("Choose between 1 and 20 results.", "error")
        return redirect(url_for("dashboard"))

    if USE_LIVE_API:
        from google_maps import search_businesses
        businesses = search_businesses(category, location, limit)
    else:
        businesses = get_sample_businesses(category, location, limit)

    save_search_history(category, location, limit, len(businesses))

    session_data = {
        "category": category,
        "location": location,
        "businesses": businesses,
        "demo_mode": not USE_LIVE_API
    }

    from flask import session
    session["search_data"] = session_data

    return render_template(
        "index.html",
        businesses=businesses,
        category=category,
        location=location,
        demo_mode=not USE_LIVE_API
    )


@app.route("/export")
def export():
    from flask import session

    data = session.get("search_data")

    if not data or not data.get("businesses"):
        flash("Please perform a search before exporting.", "error")
        return redirect(url_for("dashboard"))

    export_to_excel(
        data["businesses"],
        data["category"],
        data["location"]
    )

    reports_folder = Path(__file__).resolve().parent / "reports"

    latest_report = max(
        reports_folder.glob("*.xlsx"),
        key=lambda file: file.stat().st_mtime
    )

    return send_file(
        latest_report,
        as_attachment=True,
        download_name=latest_report.name
    )


@app.route("/history")
def history():
    import csv
    from history import HISTORY_FILE

    records = []

    if HISTORY_FILE.exists():
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
            records = list(csv.DictReader(file))

    return render_template("history.html", records=records)


if __name__ == "__main__":
    app.run(debug=True)
