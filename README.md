# 🚦 Object Detection for Traffic Monitoring

An AI-powered **Traffic Monitoring System** built using **YOLOv8, OpenCV, Python, and Streamlit**. The project detects vehicles, counts them, and analyzes traffic density from images and video footage.

## 📌 Project Overview

This project uses **YOLOv8 object detection** and **OpenCV** to analyze traffic videos and automatically identify vehicles on the road.

The system provides **vehicle detection, vehicle counting, and traffic density analysis**, making it useful for understanding traffic conditions and demonstrating the practical application of AI and Computer Vision.

## ✨ Features

* 🚗 **Vehicle Detection** using YOLOv8
* 🔢 **Automatic Vehicle Counting**
* 📊 **Traffic Density Analysis**
* 🎥 Image and video processing
* 👁️ Real-time object detection
* 🖼️ OpenCV-based video processing
* 🌐 Interactive Streamlit web interface
* 📦 Bounding boxes, class labels, and confidence scores
* 📈 Traffic information displayed through the application

## 🛠️ Technologies Used

* **Python**
* **YOLOv8**
* **OpenCV**
* **Streamlit**
* **NumPy**
* **Ultralytics**

## ⚙️ How It Works

```text
Traffic Image / Video
        ↓
   OpenCV Processing
        ↓
    YOLOv8 Model
        ↓
   Vehicle Detection
        ↓
 ┌───────────────┬──────────────────┐
 ↓               ↓                  ↓
Vehicle       Vehicle          Traffic
Detection     Counting         Density
        ↓
   Streamlit Dashboard
```

## 📊 Main Functionalities

### 1. Vehicle Detection

YOLOv8 detects vehicles present in the traffic footage and generates bounding boxes around the detected objects.

### 2. Vehicle Counting

The system automatically counts detected vehicles, providing information about the number of vehicles present in the analyzed footage.

### 3. Traffic Density Analysis

Based on the detected vehicles, the system analyzes the traffic density and provides an indication of whether the traffic is **Low, Medium, or High**.

## 📸 Output

The application displays:

* Detected vehicles with bounding boxes
* Vehicle class labels
* Confidence scores
* Total vehicle count
* Traffic density information

## 🚀 Applications

* Smart traffic monitoring
* Vehicle counting
* Traffic density estimation
* Road surveillance
* Smart city solutions
* Intelligent transportation systems
* AI-based traffic analysis

## 🔮 Future Improvements

* ⚡ Real-time CCTV camera integration
* 🚘 Vehicle speed estimation
* 🚦 Traffic violation detection
* 📍 Multi-camera traffic monitoring
* 📈 Advanced traffic analytics dashboard
* ☁️ Cloud-based deployment

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Object-Detection-Traffic-Monitoring.git
cd Object-Detection-Traffic-Monitoring
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run main.py
```

## 👩‍💻 Author

**Manshi Chaudhary**

BCA Student | AI/ML Enthusiast

---

⭐ If you found this project useful, consider giving the repository a star!
