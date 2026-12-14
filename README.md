# Energy Market Analytics

A containerized Python application for collecting,
analyzing, visualizing, and storing electricity
market prices.

## Features

- Electricity price data from the Fraunhofer
  ISE Energy-Charts API
- Configurable bidding zone and date range
- Electricity price statistics
- Detection of negative electricity price intervals
- CSV export and price visualization
- Persistent PostgreSQL database
- Duplicate record prevention
- Multi-container architecture using Docker Compose
- Environment-based configuration

## Technology Stack

- Python
- Pandas
- Matplotlib
- Requests
- PostgreSQL
- Psycopg2
- Docker
- Docker Compose

## Architecture

Energy-Charts API -> Python Application -> PostgreSQL

The Python application also generates CSV files
and electricity price charts.

## Getting Started

Requirements: Docker and Docker Compose.

Copy `.env.example` to `.env` and configure
your database password and analysis parameters.

Build and start the application:

```bash
docker compose up --build -d
```

Run the data collection again:

```bash
docker compose run --rm app
```

View application logs:

```bash
docker compose logs app
```

Stop the services:

```bash
docker compose down
```

## Output

- Electricity price statistics
- output/electricity_prices.csv
- output/electricity_prices.png
- Historical electricity prices in PostgreSQL

The CSV and chart are replaced on each run,
while the database preserves historical records.

## Data Source

Fraunhofer ISE Energy-Charts API:
https://api.energy-charts.info/

## Future Improvements

- REST API with FastAPI
- Automated testing
- CI/CD with GitHub Actions
- Cloud deployment
- Interactive energy market dashboard