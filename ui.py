# app.py

import streamlit as st
import requests

# ----------------- CONFIG -----------------
API_URL = "http://127.0.0.1:8000/find-pgs"  # Your local FastAPI endpoint
HARD_CODED_COORDS = {"latitude": 12.9716, "longitude": 77.5946}  # Bengaluru
# ------------------------------------------

st.set_page_config(page_title="Nestly PG Finder", page_icon="🏠", layout="centered")

st.title("🏠 Nestly PG Finder")
st.markdown("Find nearby Paying Guest accommodations using Gemini AI 🔍")

# Sidebar for settings
st.sidebar.header("🔧 Search Settings")
radius_km = st.sidebar.slider("Search Radius (km)", 1, 10, 5)
num_pgs = st.sidebar.slider("Number of PGs to Fetch", 1, 10, 5)

# Search button
if st.button("🔍 Find Nearby PGs"):
    with st.spinner("Fetching nearby PGs..."):
        try:
            payload = {
                "latitude": HARD_CODED_COORDS["latitude"],
                "longitude": HARD_CODED_COORDS["longitude"],
                "radius_km": radius_km,
                "num_pgs": num_pgs
            }

            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()
                accommodations = data.get("accommodations", [])

                if accommodations:
                    st.success(f"✅ Found {len(accommodations)} PGs nearby!")

                    # Display each PG in a clean card layout
                    for pg in accommodations:
                        st.markdown("---")
                        st.subheader(f"🏡 {pg.get('name', 'Unknown PG')}")
                        st.write(f"📍 **Address:** {pg.get('address', 'N/A')}")
                        st.write(f"⭐ **Rating:** {pg.get('rating', 'N/A')} ({pg.get('reviewCount', 0)} reviews)")
                        phone = pg.get('phoneNumber') or "Not Available"
                        st.write(f"📞 **Contact:** {phone}")

                else:
                    st.warning("No accommodations found.")
            else:
                st.error(f"API Error: {response.status_code} - {response.text}")

        except Exception as e:
            st.error(f"Error fetching PGs: {e}")

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Streamlit & Gemini AI")
