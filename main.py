from flask import Flask, render_template, request
import json

app = Flask("JobScraper")


def load_jobs():
    with open("jobs.json", "r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search():
    keyword = request.args.get("keyword", "").lower()
    jobs = load_jobs()

    results = []

    for job in jobs:
        title = job["title"].lower()
        company = job["company_name"].lower()
        description = job["description"].lower()

        if keyword in title or keyword in company or keyword in description:
            results.append(job)

    return render_template(
        "search.html",
        keyword=keyword,
        jobs=results
    )


if __name__ == "__main__":
    app.run()
