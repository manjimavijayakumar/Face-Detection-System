import cv2
import streamlit as st
import numpy as np
from PIL import Image
from io import BytesIO

# PAGE SETTINGS
st.set_page_config(
    page_title="Face Detection System",
    page_icon="🔍",
    layout="wide"
)

# CUSTOM UI DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F1F5F9;
    color: #172554;
}

/* Main heading */
.title {
    text-align: center;
    color: #123B6D !important;
    font-size: 40px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #334155 !important;
    font-size: 18px;
}

/* Headings and normal text */
h2, h3 {
    color: #123B6D !important;
}

p, label {
    color: #334155 !important;
}

/* Upload section */
[data-testid="stFileUploader"] {
    background-color: #123B6D;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p {
    color: white !important;
}

/* Upload button */
[data-testid="stFileUploader"] button {
    background-color: white !important;
    color: #123B6D !important;
    border-radius: 8px;
}

[data-testid="stFileUploader"] button p {
    color: #123B6D !important;
}

/* Detection count */
[data-testid="stMetricValue"] {
    color: #123B6D !important;
    font-weight: bold;
}

/* Success message */
[data-testid="stAlert"] p {
    color: white !important;
}

/* Download button */
.stDownloadButton button {
    background-color: #123B6D !important;
    color: white !important;
    border: none !important;
    border-radius: 8px;
}

.stDownloadButton button p {
    color: white !important;
}

/* Footer */
.stCaption {
    color: #334155 !important;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<p class="title">🔍 Face Detection System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">AI-powered face detection using OpenCV</p>',
    unsafe_allow_html=True
)

st.divider()


# IMAGE UPLOAD
st.subheader("📷 Upload Your Image")
st.write("Choose an image to detect faces.")

uploaded_file = st.file_uploader(
    "Choose your photo",
    type=["jpg", "jpeg", "png"]
)


# LOAD FACE DETECTOR
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


# FACE DETECTION
if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(image)

    gray = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    result = image_array.copy()

    for (x, y, w, h) in faces:
        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3
        )

    # DETECTION RESULTS
    st.divider()
    st.subheader("🖼️ Detection Results")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Original Image")
        st.image(
            image_array,
            use_container_width=True
        )

    with col2:
        st.write("Detection Result")
        st.image(
            result,
            use_container_width=True
        )

    # DETECTION SUMMARY
    st.divider()
    st.subheader("📊 Detection Summary")

    st.metric(
        "Total Faces Detected",
        len(faces)
    )

    if len(faces) > 0:
        st.success(
            "Face detection completed successfully!"
        )
    else:
        st.info(
            "No faces detected. Try another image."
        )

    # DOWNLOAD RESULT
    output_image = Image.fromarray(result)
    image_buffer = BytesIO()

    output_image.save(
        image_buffer,
        format="PNG"
    )

    st.download_button(
        label="⬇️ Download Detection Result",
        data=image_buffer.getvalue(),
        file_name="face_detection_result.png",
        mime="image/png"
    )

else:
    st.info("Please upload an image to get started.")


# FOOTER
st.divider()

st.caption(
    "Developed using Python | OpenCV | Streamlit"
)