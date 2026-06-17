import pickle
import streamlit as st
import numpy as np

# Page title
st.markdown(
    "<h1 style='text-align:center;'>📚 Book Recommender System using Machine Learning</h1>",
    unsafe_allow_html=True
)

# Load pickle files
model = pickle.load(open('artifacts/model.pkl', 'rb'))
book_pivot = pickle.load(open('artifacts/book_pivot.pkl', 'rb'))
books_name = pickle.load(open('artifacts/books_name.pkl', 'rb'))
final_rating = pickle.load(open('artifacts/final_rating.pkl', 'rb'))


# Function to fetch book cover URLs
def fetch_poster(suggestion):
    book_names = []
    ids_index = []
    poster_url = []

    # Get recommended book names
    for book_id in suggestion[0]:
        book_names.append(book_pivot.index[book_id])

    # Find indices in final_rating dataframe
    for name in book_names:
        idx = np.where(final_rating['title'] == name)[0][0]
        ids_index.append(idx)

    # Get image URLs
    for idx in ids_index:
        url = final_rating.iloc[idx]['img_url']
        poster_url.append(url)

    return poster_url


# Recommendation function
def recommend_books(book_name):
    book_list = []

    book_id = np.where(book_pivot.index == book_name)[0][0]

    distance, suggestion = model.kneighbors(
        book_pivot.iloc[book_id, :].values.reshape(1, -1),
        n_neighbors=6
    )

    poster_url = fetch_poster(suggestion)

    for i in range(len(suggestion)):
        books = book_pivot.index[suggestion[i]]

        for j in books:
            book_list.append(j)

    return book_list, poster_url


# Dropdown menu
selected_books = st.selectbox(
    "Type or Select a Book",
    books_name
)

# Recommendation button
if st.button("📖 Get Recommendations"):

    recommendation_books, poster_url = recommend_books(selected_books)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(f"**{recommendation_books[1]}**")
        st.image(poster_url[1])

    with col2:
        st.markdown(f"**{recommendation_books[2]}**")
        st.image(poster_url[2])

    with col3:
        st.markdown(f"**{recommendation_books[3]}**")
        st.image(poster_url[3])

    with col4:
        st.markdown(f"**{recommendation_books[4]}**")
        st.image(poster_url[4])

    with col5:
        st.markdown(f"**{recommendation_books[5]}**")
        st.image(poster_url[5])
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 14px;'>
        © 2026 M. Swarna | Book Recommender System using Machine Learning
    </div>
    """,
    unsafe_allow_html=True
)