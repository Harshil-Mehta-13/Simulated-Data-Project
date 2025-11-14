from dash import dcc, Input, Output
import pandas as pd
import time

# Load the data from the CSV file
df = pd.read_csv(r"C:\Users\Admin\OneDrive\Desktop\sam_10sec_1month.csv")

# Initialize a variable to keep track of the current row index
current_row = 0

def update_data():
    global current_row
    if current_row < len(df):
        data = df.iloc[current_row]
        current_row += 1
        return data.to_dict()
    else:
        current_row = 0  # Reset to the beginning
        return df.iloc[current_row].to_dict()

# Callback to update the graph or any other component
def register_callbacks(app):
    @app.callback(
        Output('live-update-text', 'children'),
        Input('interval-component', 'n_intervals')
    )
    def update_output(n):
        data = update_data()
        return f"Current Data: {data}"  # Update this to reflect your desired output format

    @app.callback(
        Output('live-update-graph', 'figure'),
        Input('interval-component', 'n_intervals')
    )
    def update_graph(n):
        data = update_data()
        # Create a figure based on the current data
        fig = {
            'data': [
                {'x': [data['x_column']], 'y': [data['y_column']], 'type': 'line', 'name': 'Data'},
            ],
            'layout': {
                'title': 'Real-time Data Update'
            }
        }
        return fig

    # Add an interval component to trigger updates
    app.layout.children.append(
        dcc.Interval(
            id='interval-component',
            interval=10*1000,  # in milliseconds
            n_intervals=0
        )
    )