
# LeadFinder – Business Lead Generator

![LeadFinder Dashboard](screenshots/leadfinder_dashboard.png)

LeadFinder is a browser-based business prospecting application designed to help users search, organise, review and export business leads.

## Features

- Modern browser-based dashboard.
- Search businesses by category and location.
- Choose between 1 and 20 search results.
- View business names, addresses, phone numbers and websites.
- Export search results to Excel.
- View previous searches in Search History.
- Responsive interface.

## Demo Mode

The current version runs in demonstration mode using fictional sample business records.

These records are for testing and portfolio demonstrations. They are not actual Google Maps listings.

Live Google Places API integration is not enabled in this version.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Google Places API integration (prepared, not currently active)
- OpenPyXL
- CSV

## Installation

1. Clone or download this repository.
2. Open the project folder in your terminal.
3. Install the dependencies:

```bash
py -m pip install -r requirements.txt
```

4. Start the application:

```bash
py app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
Google_Maps_Lead_Generator/
│
├── app.py
├── main.py
├── google_maps.py
├── export.py
├── history.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── history.html
│
├── static/
│   └── css/
│       └── style.css
│
└── reports/
```

## Purpose

LeadFinder demonstrates how business prospecting workflows can be organised through a simple web application, with downloadable Excel reports and searchable history.

## Project Status

Portfolio demonstration version. Live API functionality and public deployment are not yet enabled.
