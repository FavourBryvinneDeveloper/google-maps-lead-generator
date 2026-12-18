
# Google Maps Lead Generator

A Python-based business lead generation application that allows users to search for businesses by category and location, view search results, maintain search history, and export reports into professionally formatted Excel spreadsheets.

## Features

- Search businesses by category and location.
- Select the number of requested results (1–20).
- Display business names and addresses.
- Export business information into Excel.
- Generate timestamped Excel reports.
- Maintain previous search history.
- Validate user input.
- Handle API and network errors.
- Offline demonstration mode with fictional sample records.

## Technologies Used

- Python
- Google Places API
- Requests
- OpenPyXL
- Python-dotenv

## Installation

Clone or download this repository.

Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## Configuration

The application currently runs in offline demonstration mode.

For optional Google Places API integration:

1. Create a Google Cloud project.
2. Enable the Places API (New).
3. Configure an eligible billing account.
4. Create an API key.
5. Create a `.env` file in the project directory.

Add:

```text
GOOGLE_MAPS_API_KEY=your_api_key_here
```

Keep your API key private. Never upload your `.env` file to GitHub.

Live API usage may incur charges. Check Google's current pricing before enabling live searches.

## Running the Application

Start the application:

```bash
py main.py
```

Follow the menu instructions to search for businesses or view previous searches.

## Generated Files

- Excel reports are saved in the `reports/` folder.
- Search history is saved in `search_history.csv`.

Generated files and private configuration are excluded from GitHub.

## Demonstration Mode

The application includes fictional sample business records for offline demonstrations.

These records are examples only and are not actual Google Maps business listings.

## Development Status

The following features have been implemented and tested in demonstration mode:

- Business search interface.
- Input validation.
- Search history storage and display.
- Excel report generation.
- Timestamped report files.

Google Places API integration has been added but live API retrieval has not yet been verified.

## Future Improvements

- Retrieve additional business contact information.
- Improve live API search functionality.
- Add more advanced filtering options.
- Improve reporting and lead management.

## License

No license has been specified yet.
