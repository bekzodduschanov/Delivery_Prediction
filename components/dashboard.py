
import streamlit as st

from components.data_service import load_dataset


def render_dashboard_overview():

    st.markdown("---")

    st.markdown("## 📊 Dashboard Overview")

    st.caption(
        "Key performance indicators based on the delivery dataset."
    )

    # Load dataset
    try:
        df = load_dataset()

    except Exception as error:
        st.error(f"Unable to load dashboard data: {error}")
        return

    # Calculate KPI values
    total_deliveries = len(df)

    avg_delivery = df["Delivery_Time"].mean()

    avg_rating = df["Agent_Rating"].mean()

    avg_distance = df["distance_km"].mean()

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="📦 Total Deliveries",
            value=f"{total_deliveries:,}"
        )

    with col2:
        st.metric(
            label="⏱️ Average Delivery Time",
            value=f"{avg_delivery:.2f} min"
        )

    with col3:
        st.metric(
            label="⭐ Average Agent Rating",
            value=f"{avg_rating:.2f} / 5"
        )

    with col4:
        st.metric(
            label="📍 Average Distance",
            value=f"{avg_distance:.2f} km"
        )

    st.markdown("---")

    # Delivery time statistics
    st.markdown("### ⏱️ Delivery Time Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Minimum Delivery Time",
            f"{df['Delivery_Time'].min():.0f} min"
        )

    with col2:
        st.metric(
            "Median Delivery Time",
            f"{df['Delivery_Time'].median():.0f} min"
        )

    with col3:
        st.metric(
            "Maximum Delivery Time",
            f"{df['Delivery_Time'].max():.0f} min"
        )

    st.markdown("---")

    # Dataset quality
    st.markdown("### 🗄️ Dataset Quality")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Records",
            f"{len(df):,}"
        )

    with col2:
        st.metric(
            "Total Features",
            len(df.columns)
        )

    with col3:
        missing_values = int(df.isna().sum().sum())

        st.metric(
            "Missing Values",
            f"{missing_values:,}"
        )
