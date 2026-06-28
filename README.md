# 🎬 Movie Recommendation System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
  <img src="https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine_Learning-orange?logo=scikitlearn">
  <img src="https://img.shields.io/badge/Pandas-Data_Analysis-blue?logo=pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical_Computing-blue?logo=numpy">
  <img src="https://img.shields.io/badge/License-MIT-green">
</p>

## 📌 Overview

This project is a **Content-Based Movie Recommendation System** developed using **Machine Learning** and **Streamlit**.

The system recommends movies similar to the movie selected by the user by analyzing textual features using **TF-IDF Vectorization** and calculating similarity with **Cosine Similarity**.

The objective of this project is to demonstrate the practical implementation of recommendation systems, feature engineering, and machine learning deployment.

---

## ✨ Features

- 🎥 Intelligent movie recommendations
- 🔍 Search any available movie
- ⚡ Instant recommendation generation
- 🧠 Content-Based Filtering
- 🎨 Interactive Streamlit Interface
- 📱 Responsive and easy-to-use UI

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Manipulation | Pandas, NumPy |
| Recommendation Technique | TF-IDF + Cosine Similarity |
| Web Framework | Streamlit |
| Model Storage | Pickle |

---

## 📂 Project Structure

```
movie-recommendation-system/
│
├── app.py
├── requirements.txt
├── README.md
│
├── df.pkl
├── indices.pkl
├── tfidf.pkl
└── tfidf_matrix.pkl
```

---

## ⚙️ Working

The recommendation system follows these steps:

1. Load the processed movie dataset.
2. Transform movie descriptions using TF-IDF Vectorizer.
3. Generate a TF-IDF feature matrix.
4. Calculate Cosine Similarity between all movies.
5. User selects a movie.
6. The system identifies the most similar movies.
7. Top recommendations are displayed instantly.

---

## 🧠 Machine Learning Approach

### Recommendation Technique

This project uses a **Content-Based Recommendation System**.

Unlike collaborative filtering, this approach recommends movies based on the similarity of movie content such as:

- Genre
- Overview
- Keywords
- Cast
- Crew

### Algorithms Used

- TF-IDF Vectorization
- Cosine Similarity

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/Shashwatsoni06/movie-recommendation-system.git
```

### Navigate to Project Folder

```bash
cd movie-recommendation-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📦 Dependencies

- Streamlit
- Pandas
- NumPy
- Scikit-learn

Install using:

```bash
pip install -r requirements.txt
```

---

## 📸 Application Preview

### Home Page

*<img width="2874" height="1308" alt="image" src="https://github.com/user-attachments/assets/e155ef64-284b-4a16-bda0-b3ff6cbdb628" />
*

---

### Recommendations

*<img width="2874" height="1280" alt="image" src="https://github.com/user-attachments/assets/06fcf370-5751-405b-8c51-8cb7e93fa8cd" />
*

---

## 🎯 Future Improvements

- Movie Poster Integration (TMDB API)
- IMDb Ratings
- Movie Trailers
- Genre Filters
- Search Suggestions
- Hybrid Recommendation System
- Collaborative Filtering
- User Authentication
- Personalized Recommendations

---

## 💡 Learning Outcomes

Through this project, I gained hands-on experience with:

- Content-Based Recommendation Systems
- Natural Language Processing (TF-IDF)
- Cosine Similarity
- Machine Learning Deployment
- Streamlit Application Development
- Model Serialization using Pickle
- Data Preprocessing

---

## 🤝 Contributing

Contributions are welcome.

If you'd like to improve this project:

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Open a Pull Request

---

## 👨‍💻 Author

### Shashwat Soni

- 💼 LinkedIn: https://www.linkedin.com/in/shashwat-soni/
- 💻 GitHub: https://github.com/Shashwatsoni06
- 💻 Live demo: https://movie-recommendation-system-cgh9c2gzcztsbc3aqsgvo2.streamlit.app/ 

---

## ⭐ Support

If you found this project useful,

⭐ Star this repository

🍴 Fork it

📢 Share it with others

---

**Made with ❤️ using Python, Machine Learning, and Streamlit**
