# Cricket Statistics Data Pipeline

This project is a comprehensive data pipeline that scrapes cricket statistics from multiple websites, cleans and processes the data, stores it in a database, and exposes it through a RESTful API. The entire process is automated to run daily, ensuring the data remains up-to-date.

## Features

* **Web Scraping**: Scrapes player and match data from multiple sources using Scrapy for static sites and Playwright for dynamic, JavaScript-rendered sites.
* **Data Processing**: Cleans and validates the scraped data using pandas to ensure consistency and accuracy before database insertion.
* **Database Integration**: Stores the cleaned data in a SQLite database using SQLAlchemy for data modeling and management.
* **RESTful API**: Provides a RESTful API built with FastAPI to serve the collected cricket data.
* **Automation**: Includes a scheduler to automatically run the scrapers and update the database every 24 hours.

## Setup and Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd task2
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Initialize the database**:
    This will create the `cricket_stats.db` file and the necessary tables.
    ```bash
    python database.py
    ```

2.  **Run the scrapers and populate the database**:
    This will run all the scrapers and populate the database with the initial data.
    ```bash
    python update_data.py
    ```

3.  **Start the API**:
    The API will be available at `http://127.0.0.1:8000`.
    ```bash
    uvicorn api:app --reload
    ```

4.  **Start the scheduler**:
    This will run the scrapers and update the database automatically every 24 hours.
    ```bash
    python scheduler.py
    ```

## API Endpoints

* **GET /players**: Returns a list of all players.
    * **Query Parameter**: `team` (e.g., `/players?team=India`) - Filters players by team.

* **GET /players/{player_id}**: Returns details for a specific player by their ID.

* **GET /teams**: Returns a list of all teams.

* **GET /matches**: Returns a list of all matches.