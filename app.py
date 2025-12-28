import streamlit as st
from movie_search import MovieAgent
from book_search import BookAgent

st.set_page_config(page_title="Search Agents", layout="centered")

st.title("🔍 Search Agents")

tab1, tab2 = st.tabs(["🎬 Movie Search", "📚 Book Search"])

movie_agent = MovieAgent("data/movies.json")
book_agent = BookAgent("data/books.json")

# Movie Section
with tab1:
    st.header("🎬 Movie Search")

    movie_name = st.text_input(
        "Enter movie name",
        key="movie_input"
    )

    if st.button("Search Movie", key="movie_btn"):
        if movie_name.strip():
            result = movie_agent.fetch_movie(movie_name)
            if result:
                st.success("Movie Found ")
                st.json(result)
            else:
                st.error("Movie not found ")
        else:
            st.warning("Please enter a movie name")

# Book Section
with tab2:
    st.header("📚 Book Search")

    book_name = st.text_input(
        "Enter book name or ISBN",
        key="book_input"
    )

    if st.button("Search Book", key="book_btn"):
        if book_name.strip():
            result = book_agent.fetch_book(book_name)
            if result:
                st.success("Book Found")
                st.json(result)
            else:
                st.error("Book not found ")
        else:
            st.warning("Please enter a book name or ISBN")
