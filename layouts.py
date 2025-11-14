from dash import html, dcc

layout = html.Div([
    html.H1("Real-Time Data Dashboard"),
    dcc.Graph(id='live-update-graph'),
    dcc.Interval(
        id='interval-component',
        interval=10*1000,  # in milliseconds
        n_intervals=0
    ),
    html.Div(id='live-update-text')
])