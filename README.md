# AI-Powered Smart Waste Segregation System


The AI-Powered Smart Waste Segregation System is a web application that classifies waste into Organic and Inorganic categories using Artificial Intelligence. The application uses the YOLOv5 object detection model and provides an instant prediction with a disposal recommendation.

---

# Features

* Upload a waste image
* AI-based waste detection
* Organic/Inorganic classification
* Confidence score display
* Disposal recommendation
* User-friendly web interface

---

## Technologies Used

* Python
* Flask
* YOLOv5
* PyTorch
* OpenCV
* HTML
* CSS
* Bootstrap

---

## Project Structure

```
AI-powered-smart-segregation
│
├── model
├── static
├── templates
├── yolov5
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <https://github.com/meghakulkarni27/Ai-powered-waste-segregation/edit/main/README.md>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Open:

```
http://127.0.0.1:5000
```

---

## How It Works

1. Upload a waste image.
2. The YOLOv5 model analyzes the image.
3. The application classifies the waste.
4. The processed image is displayed.
5. A disposal recommendation is shown.

---

## Future Scope

* Multi-category waste classification
* Real-time webcam detection
* Recycling information
* Mobile application integration
* Smart bin integration

---

## Developer

**Megha Kulkarni**

Master of Computer Applications (MCA)

M.S. Ramaiah University of Applied Sciences


## 📙 Reference

Thanks to their great works：
- https://github.com/ultralytics/yolov5
- https://github.com/robmarkcole/yolov5-flask
