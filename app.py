
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Farming AI Assistant",
    page_icon="🌱",
    layout="wide"
)

# Application title
st.title("🌱 Smart Farming AI Assistant")

st.write(
    "Your intelligent assistant for crop disease analysis "
    "and farming recommendations."
)

st.divider()

# Farmer input
st.header("Tell us about your crop")

crop_name = st.text_input(
    "Enter your crop name",
    placeholder="Example: Tomato, Potato, Rice"
)

problem = st.text_area(
    "Describe your crop problem",
    placeholder="Example: My tomato leaves are turning yellow..."
)

# Image upload
uploaded_image = st.file_uploader(
    "Upload a crop image",
    type=["jpg", "jpeg", "png"]
)

# Submit button
if st.button("Analyze Crop 🌿"):

    if not crop_name or not problem:
        st.warning("Please enter your crop name and problem.")

    else:
        st.success("Your crop information has been received!")

        st.write("Crop:", crop_name)
        st.write("Problem:", problem)

        if uploaded_image:
            st.image(uploaded_image, caption="Uploaded Crop Image")

        st.info(
            "AI analysis will be integrated in the next development steps."
        )
