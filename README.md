# Dash Real-Time Data Dashboard

This project is a Dash application that simulates real-time data updates from a CSV file. The dashboard displays data with animations and updates every 10 seconds, providing an interactive experience for users.

## Project Structure

```
dash-realtime-app
├── src
│   ├── app.py             # Main entry point of the Dash application
│   ├── callbacks.py       # Callback functions for interactivity
│   ├── layouts.py         # Layout definitions for the dashboard
│   ├── utils.py           # Utility functions for data processing
│   └── assets
│       └── styles.css     # Custom styles for the dashboard
├── data
│   └── sam_10sec_1month.csv # CSV file containing the data
├── requirements.txt       # Project dependencies
├── .gitignore             # Files and directories to ignore in Git
└── README.md              # Documentation for the project
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd dash-realtime-app
   ```

2. **Create a virtual environment** (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages**:
   ```
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```
   python src/app.py
   ```

5. **Open your web browser** and navigate to `http://127.0.0.1:8050` to view the dashboard.

## Usage Guidelines

- The dashboard will automatically update every 10 seconds, simulating real-time data updates from the provided CSV file.
- Users can interact with the dashboard components to explore the data visually.

## Dependencies

This project requires the following Python packages:
- Dash
- Plotly
- Pandas

Make sure to install these packages using the `requirements.txt` file provided in the project.