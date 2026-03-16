import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="ML Prediction App", page_icon="🎯", layout="centered")
st.title("🎯 ML Prediction App")
st.write("Enter your data below to get a prediction.")

# Sidebar
try:
    health = requests.get(f"{API_URL}/health", timeout=5)
    if health.status_code == 200:
        st.sidebar.success("✅ API Connected")
    else:
        st.sidebar.error("❌ API Error")
except:
    st.sidebar.error("❌ API Offline")
    st.sidebar.info("Start API: `python -m uvicorn api.main:app --reload`")

with st.sidebar:
    st.divider()
    st.header("ℹ️ About This App")
    st.write("""
    This app predicts outcomes based on your input.
    
    **How to use:**
    1. Enter your data
    2. Click 'Get Prediction'
    3. View results
    """)
    st.divider()
    st.header("📊 Model Info")
    st.write("Model: Logistic Regression")
    st.write("Features: 2")

st.divider()

# Input form
st.subheader("📝 Enter Your Data")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        feature1 = st.number_input(
            "Feature 1",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            help="Enter a numeric value between 0 and 100"
        )

    with col2:
        feature2 = st.selectbox(
            "Feature 2",
            ["category_a", "category_b", "category_c"],
            help="Select one of the available categories"
        )

    submitted = st.form_submit_button("🔮 Get Prediction", use_container_width=True)

# Prediction
if submitted:
    with st.spinner("🔮 Making prediction..."):
        try:
            response = requests.post(
                f"{API_URL}/predict",
                json={"feature1": feature1, "feature2": feature2},
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()

                st.divider()
                st.subheader("📊 Results")

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Prediction", result.get("prediction"))
                with col2:
                    if result.get("confidence"):
                        st.metric("Confidence", f"{result['confidence']:.1%}")

                st.success("✅ Prediction complete!")

                with st.expander("🔍 View API Response"):
                    st.json(result)

            else:
                st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")

        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to API. Make sure the server is running!")
        except requests.exceptions.Timeout:
            st.error("❌ Request timed out. Try again.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

st.divider()
st.caption("Built with ❤️ by Team [Daniel] | AIE1014 Capstone Project")
