"""Interactive SpaceX launch-record dashboard for the IBM capstone lab."""

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
)
DATA_FILE = Path(__file__).with_name("spacex_launch_dash.csv")

# Prefer the downloaded course CSV and retain the official URL as a fallback.
spacex_df = pd.read_csv(DATA_FILE if DATA_FILE.exists() else DATA_URL)
max_payload = float(spacex_df["Payload Mass (kg)"].max())
min_payload = float(spacex_df["Payload Mass (kg)"].min())
launch_sites = sorted(spacex_df["Launch Site"].dropna().unique())


app = Dash(__name__)

app.layout = html.Div(
    children=[
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={
                "textAlign": "center",
                "color": "#503D36",
                "fontSize": 40,
            },
        ),

        # TASK 1: Launch-site dropdown.
        dcc.Dropdown(
            id="site-dropdown",
            options=[{"label": "All Sites", "value": "ALL"}]
            + [{"label": site, "value": site} for site in launch_sites],
            value="ALL",
            placeholder="Select a Launch Site",
            searchable=True,
            clearable=False,
            style={"width": "100%"},
        ),
        html.Br(),

        # TASK 2: Overall/site-specific success pie chart.
        dcc.Graph(id="success-pie-chart"),
        html.Br(),

        html.P("Payload range (Kg):"),

        # TASK 3: Payload-range slider.
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=1000,
            marks={value: str(value) for value in range(0, 10001, 2500)},
            value=[min_payload, max_payload],
            allowCross=False,
        ),

        # TASK 4: Payload-versus-outcome scatter chart.
        dcc.Graph(id="success-payload-scatter-chart"),
    ],
    style={"padding": "20px"},
)


@app.callback(
    Output("success-pie-chart", "figure"),
    Input("site-dropdown", "value"),
)
def update_pie_chart(selected_site):
    """Create an overall success-by-site pie or one site's outcome pie."""
    if selected_site == "ALL":
        successful_launches = (
            spacex_df[spacex_df["class"] == 1]
            .groupby("Launch Site", as_index=False)
            .size()
            .rename(columns={"size": "Successful Launches"})
        )
        return px.pie(
            successful_launches,
            values="Successful Launches",
            names="Launch Site",
            title="Total Successful Launches by Site",
        )

    site_df = spacex_df[spacex_df["Launch Site"] == selected_site].copy()
    site_df["Outcome"] = site_df["class"].map({0: "Failure", 1: "Success"})
    outcome_counts = site_df.groupby("Outcome", as_index=False).size()
    return px.pie(
        outcome_counts,
        values="size",
        names="Outcome",
        title=f"Launch Outcomes for {selected_site}",
        color="Outcome",
        color_discrete_map={"Success": "#2ca02c", "Failure": "#d62728"},
    )


@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    [
        Input("site-dropdown", "value"),
        Input("payload-slider", "value"),
    ],
)
def update_scatter_chart(selected_site, payload_range):
    """Plot launch outcomes within the selected payload range and site."""
    low, high = payload_range
    filtered_df = spacex_df[
        spacex_df["Payload Mass (kg)"].between(low, high, inclusive="both")
    ]

    if selected_site != "ALL":
        filtered_df = filtered_df[filtered_df["Launch Site"] == selected_site]
        title = f"Payload vs. Launch Outcome for {selected_site}"
    else:
        title = "Payload vs. Launch Outcome for All Sites"

    return px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Launch Site", "Booster Version"],
        title=title,
        labels={"class": "Launch Outcome (0 = Failure, 1 = Success)"},
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=False)
