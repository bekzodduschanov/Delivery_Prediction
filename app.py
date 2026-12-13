
import streamlit as st
from pathlib import Path
from components.api_service import get_prediction
# ==========================================
# COMPONENT IMPORTS
# ==========================================

from components.header import render_header
from components.order_form import render_order_form
from components.dashboard import render_dashboard_overview
from components.dataset import render_dataset_explorer
from components.prediction import render_prediction
from components.metrics import (
    render_order_metrics,
    render_model_status
)
from components.charts import render_analytics
from components.process import render_process
from components.footer import render_footer


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Delivery Time Prediction",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================

css_path = Path(__file__).parent / "styles" / "style.css"

if css_path.exists():
    css_content = css_path.read_text(encoding="utf-8")
    st.html(f"<style>{css_content}</style>")


# ==========================================
# SESSION STATE
# ==========================================

if "order" not in st.session_state:
    st.session_state["order"] = None

if "prediction" not in st.session_state:
    st.session_state["prediction"] = None


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    # 1. Header
    render_header()

    # 2. Dashboard Overview
    render_dashboard_overview()

    # 3. New Delivery Order
    new_order = render_order_form()

    # 4. Save submitted order
    
    # Save submitted order and request prediction
    
    # 4. Save submitted order and request prediction

    if new_order is not None:

        st.session_state["order"] = new_order

        with st.spinner("Processing delivery prediction..."):

            result = get_prediction(new_order)

        st.session_state["prediction"] = result

    # 5. Retrieve session data

    order = st.session_state["order"]
    prediction_result = st.session_state["prediction"]

    # 6. Delivery Metrics
    if order is not None:
        render_order_metrics(order)
        render_model_status()

    # 7. Prediction Overview
    render_prediction(order, prediction_result)

    # 8. Dataset Explorer
    render_dataset_explorer()

    # 9. Delivery Analytics
    render_analytics()

    # 10. How It Works
    render_process()

    # 11. Footer
    render_footer()


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
