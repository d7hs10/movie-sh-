import streamlit as st
import random

# نخزن الأفلام بشكل ثابت داخل الجلسة
if "movies" not in st.session_state:
    st.session_state.movies = []

st.title("🌟 Smart Movie Recommendation System 🌟")

def add_movie():
    movie = st.text_input("enter movie name:")
    if st.button("Add Movie"):
        if movie:
            st.session_state.movies.append(movie)
            st.success("movie added successfully🌟💘!")

def show_movies():
    if len(st.session_state.movies) == 0:
        st.write("no movies available.")
    else:
        st.write("your movies list:")
        for i, movie in enumerate(st.session_state.movies, 1):
            st.write(i, movie)

def delete_movie():
    movie = st.text_input("enter movie name to delete:")
    if st.button("Delete Movie"):
        if movie in st.session_state.movies:
            st.session_state.movies.remove(movie)
            st.success("movie deleted successfully🪄!")
        else:
            st.error("movie not found🤔.")

def recommend_movie():
    if len(st.session_state.movies) == 0:
        st.write("No movies to recommend.")
    else:
        if st.button("Recommend"):
            st.info("recommended movie: " + random.choice(st.session_state.movies))

menu = st.selectbox(
    "choose option",
    ["Add Movie", "Show Movies", "Delete Movie", "Recommend Movie"]
)

if menu == "Add Movie":
    add_movie()

elif menu == "Show Movies":
    show_movies()

elif menu == "Delete Movie":
    delete_movie()

elif menu == "Recommend Movie":
    recommend_movie()