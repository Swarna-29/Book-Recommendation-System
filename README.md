# Book Recommendation System using Machine Learning

## Overview

This project is a Book Recommendation System built using Machine Learning. It recommends books similar to a selected book using the K-Nearest Neighbors (KNN) algorithm and provides an interactive user interface using Streamlit.

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

## Features

* Recommend similar books based on user selection
* Interactive Streamlit web interface
* Display book cover images
* Machine Learning-based recommendation system
* Fast predictions using pre-trained model files

## Machine Learning Algorithm

* K-Nearest Neighbors (KNN)

## Dataset

The project uses the **book dataset**.

Dataset files used:

* `data/BX-Books.csv`
* `data/BX-Book-Ratings.csv`
* `data/BX-Users.csv`

**Note:** Dataset files are not included in this repository due to GitHub file size limitations.

## Project Structure

```text
Book-Recommendation-System
│
├── app.py
├── books recommender.ipynb
├── README.md
├── requirements.txt
├── artifacts
│     ├── books_name.pkl
│     ├── book_pivot.pkl
│     ├── final_rating.pkl
│     └── model.pkl
├── data
│     ├── BX-Book-Ratings.csv
│     ├── BX-Books.csv
│     └── BX-Users.csv
```


## Run the Application

```bash
streamlit run app.py
```

## Output

* Select a book from the dropdown menu.
* Click the recommendation button.
* View similar recommended books with their cover images.