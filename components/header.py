
import streamlit as st


def render_header():

    st.html("""
    <div class="hero">

        <div class="brand">
            DELIVERY INTELLIGENCE PLATFORM
        </div>

        <h1>🚚 Delivery Time Prediction</h1>

        <div class="hero-description">
            Predict delivery duration using historical data
            and contextual delivery factors with Machine Learning.
            Make smarter logistics decisions.
        </div>

        <div class="hero-footer">
            <span>✦ Machine Learning</span>
            <span>◷ Delivery Analytics</span>
            <span>⌖ Smart Logistics</span>
        </div>

    </div>
    """)
