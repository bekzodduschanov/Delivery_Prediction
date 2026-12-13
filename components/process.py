
import streamlit as st


def render_process():

    st.markdown("---")

    st.markdown("## ⚙️ How It Works")

    st.caption(
        "From order information to intelligent delivery prediction."
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        st.html("""
        <div class="process-card">
            <div class="process-number">STEP 01</div>
            <div class="process-title">📦 Order Details</div>
            <div class="process-text">
                Collect distance, traffic, weather,
                vehicle and delivery area information.
            </div>
        </div>
        """)

    with col2:

        st.html("""
        <div class="process-card">
            <div class="process-number">STEP 02</div>
            <div class="process-title">🧠 Machine Learning</div>
            <div class="process-text">
                Process order features using the
                trained regression model.
            </div>
        </div>
        """)

    with col3:

        st.html("""
        <div class="process-card">
            <div class="process-number">STEP 03</div>
            <div class="process-title">⏱️ Delivery Prediction</div>
            <div class="process-text">
                Return the estimated delivery
                duration in minutes.
            </div>
        </div>
        """)
