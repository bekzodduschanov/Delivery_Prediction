
import streamlit as st
import pandas as pd
import plotly.express as px

from components.data_service import load_dataset


# ==========================================
# CHART CONFIGURATION
# ==========================================

CHART_COLOR = "#F97316"
CHART_TEMPLATE = "plotly_white"


# ==========================================
# COLUMN DETECTION
# ==========================================

def normalize_column(name):
    return "".join(
        char.lower()
        for char in str(name)
        if char.isalnum()
    )


def find_column(df, candidates):

    columns = {
        normalize_column(column): column
        for column in df.columns
    }

    for candidate in candidates:

        normalized = normalize_column(candidate)

        if normalized in columns:
            return columns[normalized]

    return None


# ==========================================
# COMMON CHART LAYOUT
# ==========================================

def configure_chart(fig, height=320):

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        margin=dict(l=20, r=20, t=35, b=20),
        font=dict(
            family="Arial",
            size=12,
            color="#142C4B"
        ),
        showlegend=False
    )

    return fig


# ==========================================
# DELIVERY TIME DISTRIBUTION
# ==========================================

def render_delivery_distribution(df, target):

    st.markdown("### ⏱️ Delivery Time Distribution")

    data = pd.to_numeric(
        df[target], errors="coerce"
    ).dropna()

    if data.empty:
        st.warning("No valid delivery time data available.")
        return

    fig = px.histogram(
        data_frame=pd.DataFrame({
            "Delivery Time (min)": data
        }),
        x="Delivery Time (min)",
        nbins=30,
        color_discrete_sequence=[CHART_COLOR],
        labels={
            "Delivery Time (min)": "Delivery Time (minutes)",
            "count": "Number of Deliveries"
        }
    )

    fig.update_traces(
        marker_line_width=0
    )

    fig.update_layout(
        xaxis_title="Delivery Time (minutes)",
        yaxis_title="Number of Deliveries"
    )

    st.plotly_chart(
        configure_chart(fig),
        use_container_width=True
    )


# ==========================================
# TRAFFIC IMPACT
# ==========================================

def render_traffic_impact(df, target, traffic):

    st.markdown("### 🚗 Traffic Impact")

    data = df[[traffic, target]].copy()

    data[target] = pd.to_numeric(
        data[target], errors="coerce"
    )

    data = data.dropna()

    if data.empty:
        st.warning("No traffic data available.")
        return

    summary = (
        data.groupby(traffic, observed=True)[target]
        .mean()
        .reset_index()
        .sort_values(target)
    )

    fig = px.bar(
        summary,
        x=traffic,
        y=target,
        color_discrete_sequence=[CHART_COLOR],
        labels={
            traffic: "Traffic Density",
            target: "Average Delivery Time (min)"
        },
        text_auto=".1f"
    )

    fig.update_layout(
        xaxis_title="Traffic Density",
        yaxis_title="Average Delivery Time (min)"
    )

    st.plotly_chart(
        configure_chart(fig),
        use_container_width=True
    )


# ==========================================
# WEATHER IMPACT
# ==========================================

def render_weather_impact(df, target, weather):

    st.markdown("### 🌤️ Weather Impact")

    data = df[[weather, target]].copy()

    data[target] = pd.to_numeric(
        data[target], errors="coerce"
    )

    data = data.dropna()

    if data.empty:
        st.warning("No weather data available.")
        return

    summary = (
        data.groupby(weather, observed=True)[target]
        .mean()
        .reset_index()
        .sort_values(target)
    )

    fig = px.bar(
        summary,
        x=weather,
        y=target,
        color_discrete_sequence=[CHART_COLOR],
        labels={
            weather: "Weather Conditions",
            target: "Average Delivery Time (min)"
        },
        text_auto=".1f"
    )

    fig.update_layout(
        xaxis_title="Weather Conditions",
        yaxis_title="Average Delivery Time (min)"
    )

    st.plotly_chart(
        configure_chart(fig),
        use_container_width=True
    )


# ==========================================
# VEHICLE PERFORMANCE
# ==========================================

def render_vehicle_performance(df, target, vehicle):

    st.markdown("### 🛵 Vehicle Performance")

    data = df[[vehicle, target]].copy()

    data[target] = pd.to_numeric(
        data[target], errors="coerce"
    )

    data = data.dropna()

    if data.empty:
        st.warning("No vehicle data available.")
        return

    summary = (
        data.groupby(vehicle, observed=True)[target]
        .mean()
        .reset_index()
        .sort_values(target)
    )

    fig = px.bar(
        summary,
        x=vehicle,
        y=target,
        color_discrete_sequence=[CHART_COLOR],
        labels={
            vehicle: "Vehicle Type",
            target: "Average Delivery Time (min)"
        },
        text_auto=".1f"
    )

    fig.update_layout(
        xaxis_title="Vehicle Type",
        yaxis_title="Average Delivery Time (min)"
    )

    st.plotly_chart(
        configure_chart(fig),
        use_container_width=True
    )


# ==========================================
# MAIN ANALYTICS SECTION
# ==========================================

def render_analytics():

    st.markdown("---")

    st.markdown("## 📊 Delivery Analytics")

    st.caption(
        "Explore the factors influencing delivery duration."
    )

    try:
        df = load_dataset()

    except Exception as error:
        st.error(f"Unable to load analytics data: {error}")
        return

    # Detect dataset columns

    target = find_column(
        df,
        [
            "Delivery_Time",
            "Time_taken(min)",
            "Delivery Duration",
            "Delivery_Duration"
        ]
    )

    traffic = find_column(
        df,
        [
            "Traffic",
            "Traffic_Density",
            "Road_traffic_density",
            "Traffic_Level"
        ]
    )

    weather = find_column(
        df,
        [
            "Weather",
            "Weather_Conditions",
            "Weatherconditions",
            "Weather_Condition"
        ]
    )

    vehicle = find_column(
        df,
        [
            "Vehicle",
            "Vehicle_Type",
            "Type_of_vehicle",
            "Vehicle_Type_Name"
        ]
    )

    if target is None:
        st.error(
            "Delivery time column was not found in the dataset."
        )
        return

    st.success(
        f"Analytics connected to dataset: {len(df):,} records"
    )

    # First row

    col1, col2 = st.columns(2, gap="large")

    with col1:
        render_delivery_distribution(df, target)

    with col2:

        if traffic:
            render_traffic_impact(df, target, traffic)
        else:
            st.warning("Traffic column was not found.")

    st.markdown("---")

    # Second row

    col1, col2 = st.columns(2, gap="large")

    with col1:

        if weather:
            render_weather_impact(df, target, weather)
        else:
            st.warning("Weather column was not found.")

    with col2:

        if vehicle:
            render_vehicle_performance(df, target, vehicle)
        else:
            st.warning("Vehicle column was not found.")
