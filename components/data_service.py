
from pathlib import Path
import pandas as pd
import streamlit as st


# ==========================================
# DATASET CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "delivery_clean.csv"
)


# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data(show_spinner="Loading delivery dataset...")
def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    return df


# ==========================================
# DATASET SUMMARY
# ==========================================

def get_dataset_summary(df):

    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2),
            2
        ),
        "average_delivery": round(
            df["Delivery_Time"].mean(), 2
        ) if "Delivery_Time" in df.columns else None
    }


# ==========================================
# COLUMN INFORMATION
# ==========================================

def get_column_information(df):

    information = []

    for column in df.columns:

        sample_values = (
            df[column]
            .dropna()
            .astype(str)
            .unique()[:3]
        )

        information.append({
            "Column": column,
            "Data Type": str(df[column].dtype),
            "Non-Null": int(df[column].notna().sum()),
            "Missing": int(df[column].isna().sum()),
            "Unique Values": int(df[column].nunique()),
            "Sample Values": ", ".join(sample_values)
        })

    return pd.DataFrame(information)


# ==========================================
# FILTER DATASET
# ==========================================

def filter_dataset(
    df,
    search_text="",
    filters=None
):

    filtered = df.copy()

    if search_text:

        search_text = search_text.strip()

        mask = filtered.astype(str).apply(
            lambda column: column.str.contains(
                search_text,
                case=False,
                na=False,
                regex=False
            )
        ).any(axis=1)

        filtered = filtered[mask]

    if filters:

        for column, value in filters.items():

            if value != "All" and column in filtered.columns:

                filtered = filtered[
                    filtered[column] == value
                ]

    return filtered
