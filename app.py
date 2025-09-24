import os
import json
import asyncio
import csv
import io
from flask import Flask, render_template, Response
from scraper import run_scraper

app = Flask(__name__)

# Define the path for the data file
DATA_FILE = "matches.json"

@app.route('/')
def index():
    """
    Main route to display the match data.
    If the data file doesn't exist, it runs the scraper first.
    """
    if not os.path.exists(DATA_FILE):
        print(f"{DATA_FILE} not found. Running scraper to generate it.")
        asyncio.run(run_scraper(DATA_FILE))

    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            matches = json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error reading {DATA_FILE}: {e}")
        matches = []

    return render_template('index.html', matches=matches)

@app.route('/export/csv')
def export_csv():
    """
    Exports the match data as a CSV file.
    """
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            matches = json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error reading {DATA_FILE} for CSV export: {e}")
        return "Error: Could not read data file.", 500

    if not matches:
        return "Error: No data to export.", 404

    # Use an in-memory string buffer
    output = io.StringIO()
    writer = csv.writer(output)

    # Write the header row
    writer.writerow(matches[0].keys())
    # Write the data rows
    for match in matches:
        writer.writerow(match.values())

    # Get the content of the buffer
    csv_data = output.getvalue()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=matches.csv"}
    )

if __name__ == '__main__':
    app.run(debug=True)
