import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Traffic Monitoring",
    page_icon="🚦",
    layout="wide"
)


# -----------------------------
# Title
# -----------------------------

st.title("🚦 AI Traffic Monitoring System")

st.write(
    "Upload a traffic image to detect vehicles "
    "and analyze traffic density using YOLOv8."
)


# -----------------------------
# Load YOLO Model
# -----------------------------

@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")


model = load_model()


# -----------------------------
# Upload Image
# -----------------------------

uploaded_file = st.file_uploader(
    "Upload a traffic image",
    type=["jpg", "jpeg", "png"]
)


# -----------------------------
# Process Image
# -----------------------------

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    image_array = np.array(image)

    # Detect only vehicles
    results = model(
        image_array,
        classes=[1, 2, 3, 5, 7],
        verbose=False
    )


    # -----------------------------
    # Count Vehicles
    # -----------------------------

    bicycle_count = 0
    car_count = 0
    motorcycle_count = 0
    bus_count = 0
    truck_count = 0


    for box in results[0].boxes:

        class_id = int(box.cls[0])

        if class_id == 1:
            bicycle_count += 1

        elif class_id == 2:
            car_count += 1

        elif class_id == 3:
            motorcycle_count += 1

        elif class_id == 5:
            bus_count += 1

        elif class_id == 7:
            truck_count += 1


    total = (
        bicycle_count
        + car_count
        + motorcycle_count
        + bus_count
        + truck_count
    )


    # -----------------------------
    # Traffic Density
    # -----------------------------

    if total <= 10:

        traffic_density = "LOW"

    elif total <= 25:

        traffic_density = "MEDIUM"

    else:

        traffic_density = "HIGH"


    # -----------------------------
    # Display Detection
    # -----------------------------

    result_image = results[0].plot()

    st.subheader("Detection Result")

    st.image(result_image, channels="BGR")


    # -----------------------------
    # Display Statistics
    # -----------------------------

    st.subheader("Traffic Analysis")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("🚗 Cars", car_count)

    col2.metric("🏍️ Motorcycles", motorcycle_count)

    col3.metric("🚌 Buses", bus_count)

    col4.metric("🚛 Trucks", truck_count)

    col5.metric("🚦 Total", total)


    # -----------------------------
    # Traffic Density
    # -----------------------------

    st.subheader("Traffic Density")

    if traffic_density == "LOW":

        st.success("🟢 LOW TRAFFIC")

    elif traffic_density == "MEDIUM":

        st.warning("🟡 MEDIUM TRAFFIC")

    else:

        st.error("🔴 HIGH TRAFFIC")