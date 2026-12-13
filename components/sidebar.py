
import streamlit as st


def render_sidebar():
    """
    Render the order configuration sidebar.
    Returns all user input parameters.
    """

    with st.sidebar:

        st.title("📋 Order Details")
        st.caption("Configure delivery parameters")

        st.divider()

        # Distance
        distance = st.number_input(
            "Distance (km)",
            min_value=0.1,
            max_value=100.0,
            value=5.0,
            step=0.5
        )

        # Agent information
        agent_age = st.number_input(
            "Agent Age",
            min_value=18,
            max_value=60,
            value=30
        )

        agent_rating = st.slider(
            "Agent Rating",
            min_value=1.0,
            max_value=5.0,
            value=4.5,
            step=0.1
        )

        st.divider()

        # Delivery conditions
        weather = st.selectbox(
            "Weather",
            ["Sunny", "Cloudy", "Windy", "Rainy", "Stormy", "Foggy"]
        )

        traffic = st.selectbox(
            "Traffic",
            ["Low", "Medium", "High", "Jam"]
        )

        vehicle = st.selectbox(
            "Vehicle",
            ["Motorcycle", "Scooter", "Bicycle", "Car"]
        )

        area = st.selectbox(
            "Delivery Area",
            ["Urban", "Suburban", "Rural"]
        )

        category = st.selectbox(
            "Category",
            [
                "Clothing",
                "Electronics",
                "Food",
                "Books",
                "Grocery",
                "Other"
            ]
        )

        st.divider()

        predict_button = st.button(
            "🚀 Predict Delivery Time",
            use_container_width=True
        )

    # Return all input values
    return {
        "distance": distance,
        "agent_age": agent_age,
        "agent_rating": agent_rating,
        "weather": weather,
        "traffic": traffic,
        "vehicle": vehicle,
        "area": area,
        "category": category,
        "predict_button": predict_button
    }
