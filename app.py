from dash import Dash, html, dcc
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

# ...existing code...
# Load the data
df = pd.read_csv(r"C:\Users\Admin\OneDrive\Desktop\Dash App\dash-realtime-app\data\sam_10sec_1month.csv")

# Try to pick sensible x and y columns
# Prefer a datetime-like column for x, otherwise use the first column.
x_col = None
for c in df.columns:
    if pd.api.types.is_datetime64_any_dtype(df[c]) or 'time' in c.lower() or 'date' in c.lower():
        x_col = c
        break
if x_col is None:
    # attempt to parse first column as datetime
    try:
        df[df.columns[0]] = pd.to_datetime(df[df.columns[0]])
        x_col = df.columns[0]
    except Exception:
        x_col = df.columns[0]

# For y, pick the first numeric column (not the x column)
numeric_cols = df.select_dtypes(include='number').columns.tolist()
y_col = None
for c in numeric_cols:
    if c != x_col:
        y_col = c
        break
if y_col is None:
    # fallback to second column if present
    y_col = df.columns[1] if len(df.columns) > 1 else df.columns[0]

# Initialize the Dash app
app = Dash(__name__)

# Define the layout of the app
app.layout = html.Div([
    html.H4("Simulated Real-Time Dashboard (updates every 10s)"),
    html.Div(f"x: {x_col}   |   y: {y_col}", id='cols-info'),
    dcc.Graph(id='live-update-graph'),
    dcc.Interval(
        id='interval-component',
        interval=10*1000,  # 10 seconds in milliseconds
        n_intervals=0,
        max_intervals=-1
    )
])

# Callback to update the graph
@app.callback(
    Output('live-update-graph', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_graph(n):
    try:
        if n < 0:
            n = 0
        # slice rows up to and including current index to simulate cumulative live data
        up_to = min(n + 1, len(df))
        if up_to <= 0:
            return px.line(title="Waiting for data...")
        slice_df = df.iloc[:up_to].copy()
        # Ensure x column is parsed correctly for plotting
        try:
            slice_df[x_col] = pd.to_datetime(slice_df[x_col])
        except Exception:
            pass
        fig = px.line(slice_df, x=x_col, y=y_col, title="Real-Time Simulated Data")
        fig.update_traces(mode='lines+markers')
        return fig
    except Exception as e:
        # return a simple error figure so the app doesn't crash; also print to console
        print("update_graph error:", e)
        return {
            "data": [],
            "layout": {"title": f"Error updating graph: {e}"}
        }

# Run the app
if __name__ == '__main__':
    app.run(debug=True)