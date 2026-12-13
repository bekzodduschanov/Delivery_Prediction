
import streamlit as st
import math


def validate_prediction(prediction):
    """
    Validate the response received from the ML backend.
    Expected: eta_minutes (positive numeric value).
    """

    if not isinstance(prediction, dict):
        return False

    eta = prediction.get("eta_minutes")

    if isinstance(eta, bool):
        return False

    if not isinstance(eta, (int, float)):
        return False

    if not math.isfinite(eta) or eta <= 0:
        return False

    return True


def render_prediction(order, prediction=None):

    st.markdown("---")

    st.markdown("### ⏱️ Prediction Overview")

    st.caption(
        "Estimated delivery duration and submitted order information."
    )

    # No order submitted
    if order is None:

        st.html("""
        <div class="placeholder-card">
            <div class="placeholder-icon">⏱️</div>

            <div class="placeholder-title">
                Ready to predict?
            </div>

            <div class="placeholder-text">
                Enter your delivery information above and click
                Predict Delivery Time to submit your order.
            </div>
        </div>
        """)

        return

    # Validate backend response
    prediction_ready = validate_prediction(prediction)

    if isinstance(prediction, dict) and prediction.get("error"):
        st.error(f"Prediction API Error: {prediction['error']}")

    col1, col2 = st.columns([1.2, 1], gap="large")

    with col1:

        if prediction_ready:

            eta = prediction["eta_minutes"]

            model_name = prediction.get(
                "model_name",
                "Machine Learning Model"
            )

            st.html(f"""
            <div class="result-card">

                <div class="result-label">
                    ESTIMATED DELIVERY TIME
                </div>

                <div class="result-value">
                    {eta:.1f} min
                </div>

                <div class="result-note">
                    Estimated delivery duration based on
                    the submitted order information.
                </div>

                <div style="
                    margin-top:18px;
                    font-size:12px;
                    color:#D9E5F3;
                ">
                    MODEL: {model_name}
                </div>

            </div>
            """)

            st.success("Delivery prediction completed successfully.")

        else:

            st.html("""
            <div class="result-card">

                <div class="result-label">
                    ESTIMATED DELIVERY TIME
                </div>

                <div class="result-value">
                    -- min
                </div>

                <div class="result-note">
                    Your order has been received.
                    Waiting for the Machine Learning backend
                    to calculate the estimated delivery time.
                </div>

                <div style="
                    margin-top:18px;
                    font-size:12px;
                    color:#D9E5F3;
                ">
                    MODEL STATUS: WAITING FOR INTEGRATION
                </div>

            </div>
            """)

    with col2:

        with st.container(border=True):

            st.markdown("#### 📋 Order Summary")

            st.write(
                f"**Distance:** {order['distance']:.1f} km"
            )

            st.write(
                f"**Traffic:** {order['traffic']}"
            )

            st.write(
                f"**Weather:** {order['weather']}"
            )

            st.write(
                f"**Vehicle:** {order['vehicle']}"
            )

            st.write(
                f"**Delivery Area:** {order['area']}"
            )

    # Prediction status
    st.markdown("#### Prediction Status")

    if prediction_ready:

        st.success(
            "Prediction available — ML model response received."
        )

    elif isinstance(prediction, dict) and prediction.get("error"):

        st.error(
            "Prediction failed. Please try again later."
        )

    elif prediction is not None:

        st.error(
            "Invalid prediction response received from the backend."
        )

    else:

        st.info(
            "Waiting for ML model integration. "
            "No estimated delivery time is available yet."
        )
