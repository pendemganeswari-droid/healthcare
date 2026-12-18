
import streamlit as st

# --------------------------------
# 1. Page Configuration
# --------------------------------
st.set_page_config(
    page_title="MediCare AI",
    page_icon="🏥",
    layout="wide"
)

# --------------------------------
# 2. Application Header
# --------------------------------
st.title("🏥 MediCare AI")
st.subheader("Your Intelligent Healthcare Assistant")

st.write(
    "Welcome to MediCare AI! "
    "Your AI-powered healthcare information companion."
)

st.divider()

# --------------------------------
# 3. Sidebar Navigation
# --------------------------------
st.sidebar.title("🏥 MediCare AI")
st.sidebar.write("Healthcare Services")

menu = st.sidebar.radio(
    "Select a service",
    [
        "Home",
        "Health Chat",
        "Medical Reports",
        "Medical Knowledge",
        "Appointments",
        "Emergency Assistant"
    ]
)

# --------------------------------
# 4. Home Page
# --------------------------------
if menu == "Home":

    st.header("Welcome to MediCare AI")
    st.info("Explore our healthcare assistance services.")

    st.divider()

    st.subheader("Our Healthcare Services")

    # First row of service cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🤖 AI Health Chat")
        st.write("Ask general health-related questions.")

    with col2:
        st.info("📄 Medical Reports")
        st.write("Upload and understand medical reports.")

    with col3:
        st.info("📚 Medical Knowledge")
        st.write("Explore trusted health information.")

    # Second row of service cards
    col4, col5, col6 = st.columns(3)

    with col4:
        st.info("📅 Appointments")
        st.write("Manage healthcare appointment requests.")

    with col5:
        st.info("🚨 Emergency Assistant")
        st.write("Get urgent-care safety guidance.")

    with col6:
        st.info("🔒 Privacy")
        st.write("Learn how your health information is protected.")

# --------------------------------
# 5. Health Chat Page
# --------------------------------
elif menu == "Health Chat":

    st.header("🤖 AI Healthcare Chatbot")
    st.write("Ask general health-related questions.")

    st.info("AI chatbot functionality will be added in Week 2.")

# --------------------------------
# 6. Medical Reports Page
# --------------------------------
elif menu == "Medical Reports":

    st.header("📄 Medical Report Analyzer")
    st.write("Upload and understand your medical reports.")

    st.info("PDF report analysis will be developed in Week 4.")

# --------------------------------
# 7. Medical Knowledge Page
# --------------------------------
elif menu == "Medical Knowledge":

    st.header("📚 Medical Knowledge Assistant")
    st.write("Find information from trusted medical sources.")

    st.info("RAG functionality will be developed in Week 3.")

# --------------------------------
# 8. Appointments Page
# --------------------------------
elif menu == "Appointments":

    st.header("📅 Appointment Management")
    st.write("Manage your healthcare appointment requests.")

    st.info("Appointment management will be developed in Week 5.")

# --------------------------------
# 9. Emergency Assistant Page
# --------------------------------
elif menu == "Emergency Assistant":

    st.header("🚨 Emergency Safety Assistant")

    st.error(
        "If you may be experiencing a medical emergency, "
        "contact emergency services immediately. "
        "Do not wait for an AI response."
    )

    st.info(
        "In India, call 112 for emergency assistance."
    )

# --------------------------------
# 10. Footer
# --------------------------------
st.divider()

st.caption(
    "MediCare AI | Healthcare Information Assistant | "
    "Not a replacement for professional medical advice."
)
