
import streamlit as st
import math


def validate_order(distance, weather, traffic, vehicle, area):
    """
    Validate delivery order information.
    Returns (is_valid, error_message).
    """

    # Distance validation
    if not math.isfinite(distance):
        return False, "Distance must be a valid number."

    if distance < 0.1 or distance > 100:
        return False, "Distance must be between 0.1 and 100 km."

    # Required field validation
    if not weather:
        return False, "Please select weather conditions."

    if not traffic:
        return False, "Please select traffic density."

    if not vehicle:
        return False, "Please select a vehicle type."

    if not area:
        return False, "Please select a delivery area."

    return True, None


def render_order_form():

    st.markdown("### 📦 New Delivery Order")

    st.caption(
        "Configure delivery conditions to estimate the arrival time."
    )

    with st.container(border=True):

        st.markdown("#### Order Information")

        st.caption(
            "Enter the required information for your new delivery."
        )

        with st.form("delivery_form"):

            col1, col2 = st.columns(2, gap="large")

            with col1:

                distance = st.number_input(
                 "📍 Delivery Distance (km)",
                 min_value=0.0,
                 max_value=None,
                 value=5.0,
                 step=0.5
)

                weather = st.selectbox(
                    "🌤️ Weather Conditions",
                    [
                        "Sunny",
                        "Cloudy",
                        "Windy",
                        "Rainy",
                        "Stormy",
                        "Foggy"
                    ]
                )

            with col2:

                traffic = st.selectbox(
                    "🚗 Traffic Density",
                    [
                        "Low",
                        "Medium",
                        "High",
                        "Jam"
                    ]
                )

                vehicle = st.selectbox(
                    "🚚 Vehicle Type",
                    [
                        "Motorcycle",
                        "Scooter",
                        "Car",
                        "Bicycle"
                    ]
                )

            area = st.selectbox(
                "📌 Delivery Area",
                [
                    "Urban",
                    "Suburban",
                    "Rural"
                ]
            )

            st.divider()

            submitted = st.form_submit_button(
                "🚀 Predict Delivery Time",
                use_container_width=True
            )

    if submitted:

        # Validate all inputs
        is_valid, error_message = validate_order(
            distance,
            weather,
            traffic,
            vehicle,
            area
        )

        if not is_valid:

            st.session_state["order"] = None

            st.error(f"⚠️ {error_message}")
            return None

        # Create validated order
        order = {
            "distance": float(distance),
            "weather": weather,
            "traffic": traffic,
            "vehicle": vehicle,
            "area": area
        }

        st.success("Order information validated successfully!")

        return order

    return None
