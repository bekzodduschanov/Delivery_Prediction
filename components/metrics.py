
import streamlit as st


def render_order_metrics(order):

    st.markdown("#### 📊 Delivery Parameters Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "📍 Distance",
            f"{order['distance']:.1f} km"
        )

    with col2:
        st.metric(
            "🚗 Traffic",
            order["traffic"]
        )

    with col3:
        st.metric(
            "🌤️ Weather",
            order["weather"]
        )

    with col4:
        st.metric(
            "🚚 Vehicle",
            order["vehicle"]
        )

    with col5:
        st.metric(
            "📌 Area",
            order["area"]
        )


def render_model_status():

    st.html("""
    <div style="
        background:#FFF7ED;
        border:1px solid #FED7AA;
        border-radius:10px;
        padding:14px 18px;
        color:#9A3412;
        margin-top:15px;
    ">
        <strong>Model Status:</strong>
        Waiting for ML model integration.

        <br>

        <small>
            The frontend is ready to receive predictions
            from the backend controller.
        </small>
    </div>
    """)
