🔍 Face Detection System

A Computer Vision project built using Python, OpenCV, and Streamlit to detect human faces in images and real-time webcam feeds.

🚀 Project Overview

The Face Detection System identifies human faces in uploaded images and detects faces using a webcam. It uses OpenCV's pre-trained Haar Cascade classifier to locate faces and draw bounding boxes around them.

✨ Features

- Image-based Face Detection
- Real-Time Webcam Face Detection
- Multiple Face Detection
- Face Counting
- Green Bounding Boxes
- Original and Detected Image Comparison
- Download Detection Results
- Interactive Streamlit Web Interface

🛠️ Technologies Used

- Python
- OpenCV
- Streamlit
- NumPy
- Pillow

📂 Project Structure

Face-Detection-System/
│
├── app.py
├── face_detection.py
├── webcam_detection.py
├── requirements.txt
├── README.md
└── screenshots/

⚙️ Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the Project Folder

cd Face-Detection-System

3. Install Required Libraries

pip install -r requirements.txt

4. Run the Streamlit Application

python -m streamlit run app.py

The application will open in your browser.

🧠 How It Works

1. Upload an image through the Streamlit interface.
2. Convert the image into grayscale.
3. Load the pre-trained Haar Cascade face detector.
4. Detect faces using OpenCV.
5. Draw bounding boxes around detected faces.
6. Display the total number of detected faces.
7. Download the processed image.

🎯 Learning Outcomes

- Understanding Computer Vision fundamentals.
- Working with OpenCV.
- Image processing and grayscale conversion.
- Using pre-trained face detection models.
- Building interactive applications with Streamlit.

👩‍💻 Author

Manjima V

B.Tech Artificial Intelligence and Data Science

---

Developed as a beginner-level Computer Vision project using Python and OpenCV.
