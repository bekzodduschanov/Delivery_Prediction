
import os
import requests


# ==========================================
# API CONFIGURATION
# ==========================================

API_URL = os.getenv("DELIVERY_API_URL", "").rstrip("/")

API_TIMEOUT = 15


# ==========================================
# PREDICTION REQUEST
# ==========================================

def get_prediction(order):

    if not API_URL:
        return None

    endpoint = f"{API_URL}/predict"

    try:

        response = requests.post(
            endpoint,
            json=order,
            timeout=API_TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

        if not isinstance(result, dict):
            return {
                "error": "Invalid API response format."
            }

        return result

    except requests.exceptions.Timeout:

        return {
            "error": "Prediction API request timed out."
        }

    except requests.exceptions.ConnectionError:

        return {
            "error": "Unable to connect to the prediction server."
        }

    except requests.exceptions.HTTPError as error:

        return {
            "error": f"API HTTP error: {error}"
        }

    except (ValueError, requests.exceptions.RequestException) as error:

        return {
            "error": f"Prediction request failed: {error}"
        }
