# 🤖 Decodes Labs — AI Internship Projects

Welcome to my **Decodes Labs AI Internship Projects** repository.

This repository contains **four practical Artificial Intelligence and Machine Learning projects** completed during my internship at **Decodes Labs**. These projects cover different areas of AI, including **Rule-Based AI, Machine Learning, Natural Language Processing, Recommendation Systems, and Computer Vision**.

The purpose of this internship was to gain practical experience by building real-world AI projects using Python and popular AI/ML libraries.

---

## 📌 Internship Projects

| # | Project                            | Technology           | AI/ML Concept        |
| - | ---------------------------------- | -------------------- | -------------------- |
| 1 | 🤖 Rule-Based AI Chatbot           | Python               | Rule-Based AI        |
| 2 | 🌸 Iris Flower Classification      | Python, Scikit-learn | Machine Learning     |
| 3 | 💼 AI Career Recommendation System | Python, TF-IDF       | NLP / Recommendation |
| 4 | 👁️ Object Detection System        | Python, OpenCV       | Computer Vision      |

---

# 🚀 Project 1 — Rule-Based AI Chatbot

### Overview

A simple interactive chatbot developed using Python. The chatbot uses a predefined **knowledge base** to respond to user commands.

The system supports greetings, AI-related questions, Python information, internship information, help commands, and exit commands.

### Key Features

* Interactive command-line chatbot
* Predefined knowledge base
* User input sanitization
* Multiple conversation commands
* Help command
* Exit handling
* Unknown input handling

### Technologies

* Python
* Dictionary
* Conditional Statements
* Loops
* String Processing

### Example

```text
You : hello
Bot : Hello! Nice to meet you.

You : python
Bot : Python is a popular programming language used in AI, ML, Web Development, and Data Science.

You : bye
Bot : Goodbye! Have a great day.
```

---

# 🌸 Project 2 — Iris Flower Classification

### Overview

A Machine Learning classification project that predicts the species of an Iris flower based on its physical measurements.

The project uses the **Iris dataset** provided by Scikit-learn and a **Decision Tree Classifier**.

### Input Features

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

### Target Classes

* Setosa
* Versicolor
* Virginica

### Machine Learning Workflow

```text
Dataset
   ↓
Data Exploration
   ↓
Train/Test Split
   ↓
Decision Tree Training
   ↓
Prediction
   ↓
Model Evaluation
```

### Evaluation Metrics

The model is evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score

### Technologies

* Python
* Pandas
* Scikit-learn
* Decision Tree

---

# 💼 Project 3 — AI Career Recommendation System

### Overview

An AI-based career recommendation system that recommends suitable career roles based on a user's skills.

The user enters three skills, and the system compares them with the skills associated with different careers in a dataset.

The system uses **TF-IDF Vectorization** and **Cosine Similarity** to determine the most relevant career options.

### Example

```text
Enter Skill 1: Python
Enter Skill 2: Machine Learning
Enter Skill 3: SQL
```

The system analyzes these skills and returns the:

```text
Top 5 Recommended Careers
```

### Technologies

* Python
* Pandas
* Scikit-learn
* TF-IDF
* Cosine Similarity

### Recommendation Workflow

```text
User Skills
     ↓
Combine Skills
     ↓
TF-IDF Vectorization
     ↓
Cosine Similarity
     ↓
Calculate Similarity Scores
     ↓
Sort Careers
     ↓
Top 5 Recommendations
```

### AI Concept

This project demonstrates a **content-based recommendation approach**, where recommendations are generated based on similarity between the user's skills and career requirements.

---

# 👁️ Project 4 — Object Detection Using MobileNet-SSD

### Overview

A Computer Vision project that detects multiple objects in an image using the **MobileNet-SSD** pre-trained deep learning model.

The system identifies objects and draws bounding boxes around them while displaying their confidence scores.

### Supported Objects

The model can detect common objects such as:

* Person
* Car
* Bicycle
* Dog
* Cat
* Bus
* Bottle
* Chair
* Bird
* Boat
* Horse
* Train
* Motorbike
* Airplane
* And other supported classes

### Key Features

* Image-based object detection
* Multiple object detection
* Bounding boxes
* Confidence scores
* Detection threshold
* Output image saving

### Example Output

```text
[FOUND] person: 87.42%
[FOUND] car: 76.31%
```

The processed image is saved as:

```text
output.jpg
```

### Technologies

* Python
* OpenCV
* NumPy
* MobileNet-SSD
* Deep Learning

### Detection Workflow

```text
Input Image
     ↓
Image Preprocessing
     ↓
Create Blob
     ↓
MobileNet-SSD
     ↓
Object Detection
     ↓
Confidence Filtering
     ↓
Bounding Boxes
     ↓
Output Image
```

---

# 🛠️ Technologies & Skills Demonstrated

Through these four projects, I gained practical experience with:

### Programming

* Python
* Functions
* Loops
* Conditional Statements
* Dictionaries
* File Handling
* User Input

### Machine Learning

* Dataset loading
* Data exploration
* Train/Test splitting
* Classification
* Decision Trees
* Model prediction
* Model evaluation

### Natural Language Processing

* Text preprocessing
* TF-IDF Vectorization
* Cosine Similarity
* Text-based similarity

### Recommendation Systems

* User preference/input processing
* Similarity-based recommendations
* Ranking results
* Career recommendation

### Computer Vision

* Image processing
* OpenCV
* Deep Learning models
* Object detection
* Bounding boxes
* Confidence scores
* MobileNet-SSD

---

# 📂 Repository Structure

```text
Decodes-Labs-AI-Internship/
│
├── Project-1-Rule-Based-Chatbot/
│   ├── chatbot.py
│   └── README.md
│
├── Project-2-Iris-Classification/
│   ├── iris_classification.py
│   └── README.md
│
├── Project-3-Career-Recommendation/
│   ├── career_recommendation.py
│   ├── dataset.csv
│   └── README.md
│
├── Project-4-Object-Detection/
│   ├── object_detection.py
│   ├── image.jpg
│   ├── output.jpg
│   ├── MobileNetSSD_deploy.prototxt
│   ├── MobileNetSSD_deploy.caffemodel
│   └── README.md
│
└── README.md
```

---

# 📚 Learning Outcomes

This internship provided practical exposure to multiple areas of Artificial Intelligence.

I learned how to:

* Build a rule-based AI system.
* Work with Machine Learning datasets.
* Train and evaluate classification models.
* Use Scikit-learn for Machine Learning.
* Convert text into numerical representations using TF-IDF.
* Calculate similarity using Cosine Similarity.
* Build a basic recommendation system.
* Process images using OpenCV.
* Use a pre-trained deep learning model for object detection.
* Organize and document AI projects professionally.

---

# 🎯 Internship Objective

The main objective of these projects was to transform theoretical knowledge into practical implementation.

Instead of focusing on only one AI technique, these projects provided experience across different AI domains:

```text
Rule-Based AI
      ↓
Machine Learning
      ↓
Natural Language Processing
      ↓
Recommendation Systems
      ↓
Computer Vision
```

---

# 📈 Future Improvements

These projects can be further improved by adding more advanced AI techniques.

Some possible improvements include:

* NLP-based chatbot understanding
* Machine Learning-based chatbot
* Hyperparameter tuning for classification
* Larger and real-world datasets
* More advanced recommendation algorithms
* Deep Learning-based object detection
* Real-time webcam object detection
* Web-based interfaces
* Model deployment using Flask or FastAPI

---

# 🏆 Conclusion

This repository represents my practical work completed during the **Decodes Labs AI Internship**.

The four projects demonstrate my progression from basic rule-based systems to Machine Learning, NLP-based recommendation systems, and Computer Vision.

Each project focuses on a different AI concept and helped strengthen my understanding of how Artificial Intelligence can be applied to practical problems.

---

## 👨‍💻 Author

**Ahsan Ullah**

### AI / Machine Learning Intern

This repository contains my internship projects developed as part of my learning and practical experience in Artificial Intelligence and Machine Learning.

---

⭐ **If you find this repository useful, feel free to star the repository!**

**#ArtificialIntelligence #MachineLearning #Python #NLP #ComputerVision #ScikitLearn #OpenCV #AIInternship**
