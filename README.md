# 🧠        AI-Powered Handwritten Digit Recognition Web App


<p align="center">
  <img width="1600" height="500" alt="image" src="https://github.com/user-attachments/assets/a40d3613-bb19-4937-b341-5e35d6e042c8" />

  <p align="center">
  <b>Digit Detection Process: Input → CNN Analysis → Prediction</b>
</p>
</p>
<p align="center">

<img src="https://img.shields.io/badge/AI-CNN%20Model-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Flask-Web%20Backend-black?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Accuracy-98%25+-green?style=for-the-badge"/>

</p>

<p align="center">
A real-time handwritten digit recognition web application powered by Deep Learning, TensorFlow, and Flask.
</p>

---

# 📌 Overview

This project demonstrates the practical implementation of **Deep Learning** and **Computer Vision** using a lightweight CNN model trained on a custom MNIST-style handwritten digit dataset.

The application combines:

- 🧠 Deep Learning Model (CNN)
- 🌐 Flask Backend API
- 🎨 Modern Responsive Frontend
- ⚡ Real-Time Image Prediction
- 📷 Image Upload & Preprocessing Pipeline

The project is designed to be:

- Beginner-friendly
- Lightweight
- Fast and responsive
- Easy to deploy
- Recruiter and portfolio attractive

---

# 🚀 Features

| Feature | Description |
|---|---|
| Real-Time Prediction | Predicts handwritten digits instantly |
| CNN-Based Recognition | Uses deep learning for high accuracy |
| Image Upload Support | Upload JPG/PNG digit images |
| Confidence Score | Displays prediction confidence |
| Responsive UI | Works across desktop and mobile |
| Lightweight Deployment | Optimized for fast inference |
| Flask Backend | Handles preprocessing and prediction |
| Modern UI/UX | Professional responsive interface |
| Image Preprocessing | Resize, grayscale, normalization |
| Easy Training Pipeline | Simple retraining with custom dataset |

---

# 🏗️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Flask (Python) |
| AI/ML | TensorFlow, Keras |
| Image Processing | Pillow (PIL), NumPy |
| Visualization | Matplotlib |
| Deployment | Render / Railway / Localhost |

---

# 📂 Project Structure

```bash
mnist-digit-recognition/
│
├── dataset/
│   ├── 0/
│   ├── 1/
│   ├── ...
│   └── 9/
│
├── model/
│   └── mnist_model.h5
│
├── uploads/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── train.py
├── predict.py
├── preprocess.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Getting Started

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/mnist-digit-recognition.git
```

---

## 2️⃣ Navigate to Project

```bash
cd mnist-digit-recognition
```

---

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

```txt
tensorflow==2.15
flask
numpy
pillow
matplotlib
scikit-learn
```

---

# 🧹 Dataset Preparation

Place dataset folders inside:

```bash
dataset/
```

Example:

```bash
dataset/
├── 0/
├── 1/
├── 2/
├── ...
└── 9/
```

Each folder contains images representing the corresponding digit class.

---

# 🧠 Model Training

Train the CNN model:

```bash
python train.py
```

After training:

- Model automatically saves inside:

```bash
model/mnist_model.h5
```

---

# ▶️ Run Web Application

Start Flask server:

```bash
python app.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

# 🔍 Prediction Workflow

```text
Upload Image
      ↓
Image Preprocessing
      ↓
CNN Model Prediction
      ↓
Confidence Calculation
      ↓
Result Display
```

---

# 🧠 CNN Model Architecture
<p align="center">
 <img width="672" height="409" alt="Screenshot 2026-05-25 at 12 22 26 AM" src="https://github.com/user-attachments/assets/0bb2efe9-4098-4e23-bbb3-4486cbdc4d12" />
</p>

The model is built using a Convolutional Neural Network (CNN) with the following layers:

- **Conv2D** → Extracts important features from input images (edges, shapes, patterns)  
- **MaxPooling** → Reduces spatial dimensions while keeping key features  
- **Flatten** → Converts 2D feature maps into a 1D vector  
- **Dense Layer** → Performs classification based on learned features  
- **Dropout** → Prevents overfitting by randomly disabling neurons during training  
- **Softmax** → Produces final probability distribution for digit prediction (0–9) 

---

# 🖼️ Image Preprocessing

Before prediction:

- Convert image to grayscale
- Resize to 28×28
- Normalize pixel values
- Reshape for CNN input

This improves prediction accuracy and consistency.

---

# 📊 Model Performance

| Metric | Result |
|---|---|
| Accuracy | ~98–99% |
| Inference Time | <100ms |
| Model Type | Lightweight CNN |
| Real-Time Support | Yes |

---

# 🧪 Testing

The system was tested using:

- Custom handwritten images
- Different writing styles
- Various image backgrounds
- Real-time uploads

Testing ensured:

- Stable predictions
- Fast inference
- High classification accuracy

---

# 🌟 Advantages

- Lightweight AI system
- Fast real-time predictions
- Beginner-friendly implementation
- Professional responsive UI
- Easy deployment
- Low resource consumption

---

# ⚠️ Limitations

- Supports only single digits
- Requires reasonably clear handwriting
- Not optimized for multi-digit recognition
- Limited dataset variability


---

# 📸 Recommended images:

<div align="center">

### 🏠 Homepage UI
<img width="1321" height="589" alt="image" src="https://github.com/user-attachments/assets/abed2235-8d2b-44b7-a8ef-fffe6785b6e4" />

<br><br>

### 🔮 Prediction Output
<img width="1321" height="507" alt="image" src="https://github.com/user-attachments/assets/80c85973-5811-4ac5-97df-a3ecb86ec850" />

<br><br>

### 📊 Model Accuracy
<img width="886" height="350" alt="Screenshot 2026-05-25 at 12 22 44 AM" src="https://github.com/user-attachments/assets/1789ff0f-e465-4486-bc08-f0746539aa68" />

</div>


---

# 🤝 Contributing

Contributions are welcome.

Steps:

1. Fork repository
2. Create feature branch
3. Commit changes
4. Push branch
5. Open Pull Request

---

# 🛠️ Troubleshooting

| Issue | Solution |
|---|---|
| TensorFlow installation error | Use TensorFlow 2.15 |
| OpenCV build failure | Use Pillow instead |
| Model predicts same digit | Retrain with correct preprocessing |
| Upload not working | Check form enctype |
| Flask server not starting | Activate virtual environment |

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

Developed by **Aliza Afzal**

AI/ML Enthusiast • Developer • Computer Science Student

---

# ⭐ Support

If you found this project useful:

- ⭐ Star the repository
- 🍴 Fork the project
- 🧠 Share feedback
- 🚀 Contribute improvements

---



