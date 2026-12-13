
import streamlit as st

from components.data_service import (
    load_dataset,
    get_dataset_summary,
    get_column_information,
    filter_dataset
)


def render_dataset_explorer():

    st.markdown("---")

    st.markdown("## 🗄️ Dataset Explorer")

    st.caption(
        "Explore, inspect and analyze the delivery dataset."
    )

    # ======================================
    # LOAD DATA
    # ======================================

    try:

        df = load_dataset()

    except Exception as error:

        st.error(f"Dataset loading failed: {error}")
        return

    summary = get_dataset_summary(df)

    # ======================================
    # DATASET STATUS
    # ======================================

    st.success(
        "Dataset successfully loaded from delivery_clean.csv"
    )

    # ======================================
    # OVERVIEW METRICS
    # ======================================

    st.markdown("### 📊 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Records",
            f"{summary['total_rows']:,}"
        )

    with col2:

        st.metric(
            "Total Columns",
            summary["total_columns"]
        )

    with col3:

        st.metric(
            "Missing Values",
            f"{summary['missing_values']:,}"
        )

    with col4:

        st.metric(
            "Memory Usage",
            f"{summary['memory_mb']} MB"
        )

    # ======================================
    # DATASET TABS
    # ======================================

    overview_tab, columns_tab, records_tab = st.tabs([
        "📈 Overview",
        "📋 Column Information",
        "🗂️ Dataset Records"
    ])

    # ======================================
    # OVERVIEW TAB
    # ======================================

    with overview_tab:

        st.markdown("#### Dataset Information")

        info_col1, info_col2 = st.columns(2)

        with info_col1:

            st.write("**Dataset:** delivery_clean.csv")
            st.write("**Format:** CSV")
            st.write("**Total rows:** {:,}".format(
                summary["total_rows"]
            ))
            st.write("**Total columns:** {}".format(
                summary["total_columns"]
            ))

        with info_col2:

            st.write("**Target variable:** Delivery_Time")
            st.write("**Duplicate rows:** {}".format(
                summary["duplicate_rows"]
            ))
            st.write("**Memory usage:** {} MB".format(
                summary["memory_mb"]
            ))

            if summary["average_delivery"] is not None:

                st.write(
                    "**Average delivery time:** "
                    f"{summary['average_delivery']} min"
                )

        st.markdown("---")

        st.markdown("#### Data Types Distribution")

        type_counts = (
            df.dtypes.astype(str)
            .value_counts()
            .rename_axis("Data Type")
            .reset_index(name="Columns")
        )

        st.bar_chart(
            type_counts,
            x="Data Type",
            y="Columns",
            color="#F47B20"
        )

    # ======================================
    # COLUMN INFORMATION TAB
    # ======================================

    with columns_tab:

        st.markdown("#### Dataset Schema")

        column_info = get_column_information(df)

        st.caption(
            "Explore all columns, data types, missing values "
            "and unique values."
        )

        st.dataframe(
            column_info,
            use_container_width=True,
            hide_index=True,
            height=500
        )

        st.download_button(
            label="⬇️ Download Column Information",
            data=column_info.to_csv(index=False),
            file_name="dataset_columns.csv",
            mime="text/csv"
        )

    # ======================================
    # DATASET RECORDS TAB
    # ======================================

    with records_tab:

        st.markdown("#### Dataset Records")

        st.caption(
            "Search, filter and inspect actual delivery records."
        )

        # Search
        search_text = st.text_input(
            "🔎 Search dataset",
            placeholder="Search Order ID, Weather, Vehicle..."
        )

        # Filters
        filter_columns = [
            "Weather",
            "Traffic",
            "Vehicle",
            "Area",
            "Category"
        ]

        available_filters = [
            col for col in filter_columns
            if col in df.columns
        ]

        filters = {}

        filter_cols = st.columns(len(available_filters))

        for i, column in enumerate(available_filters):

            options = ["All"] + sorted(
                df[column].dropna().unique().tolist(),
                key=str
            )

            with filter_cols[i]:

                filters[column] = st.selectbox(
                    column,
                    options,
                    key=f"dataset_filter_{column}"
                )

        # Apply filters
        filtered_df = filter_dataset(
            df,
            search_text,
            filters
        )

        st.markdown("---")

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.metric(
                "Filtered Records",
                f"{len(filtered_df):,}"
            )

        with result_col2:

            st.metric(
                "Total Dataset Records",
                f"{len(df):,}"
            )

        # Pagination / preview size
        preview_size = st.select_slider(
            "Records per page",
            options=[10, 25, 50, 100, 200],
            value=25
        )

        total_pages = max(
            1,
            (len(filtered_df) + preview_size - 1)
            // preview_size
        )

        page = st.number_input(
            "Page",
            min_value=1,
            max_value=total_pages,
            value=1,
            step=1
        )

        start = (page - 1) * preview_size
        end = start + preview_size

        page_df = filtered_df.iloc[start:end]

        st.dataframe(
            page_df,
            use_container_width=True,
            hide_index=True,
            height=450
        )

        st.caption(
            f"Showing {start + 1 if len(filtered_df) else 0}–"
            f"{min(end, len(filtered_df))} of "
            f"{len(filtered_df):,} records."
        )

        # Download filtered records
        st.download_button(
            label="⬇️ Download Filtered Dataset",
            data=filtered_df.to_csv(index=False),
            file_name="filtered_delivery_dataset.csv",
            mime="text/csv"
        )
