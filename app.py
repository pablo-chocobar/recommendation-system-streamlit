import streamlit as st
import pandas as pd
from recommender import MovieRec

# Set page config
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# Initialize the recommender
@st.cache_resource
def load_recommender():
    return MovieRec()

def main():
    st.title("🎬 Movie Recommendation System")
    st.write("Enter a movie name to get personalized recommendations!") # <p> tag in html
    
    # Load the recommender
    recommender = load_recommender()
    
    # Get list of available movies for validation
    available_movies = recommender.movies['title'].tolist()
    
    # User input
    movie_input = st.text_input("Enter a movie name:", placeholder="e.g., The Dark Knight")
    
    if movie_input:
        # Check if movie exists in our database
        if movie_input in available_movies:
            st.success(f"✅ Found '{movie_input}' in our database!")
            
            # Get recommendations+
            with st.spinner("Getting recommendations..."):
                recommendations = recommender.get_top_recommendations(movie_input, 5)
            
            if recommendations:
                st.subheader("🎯 Top 5 Recommendations:")
                
                # Display recommendations in columns
                cols = st.columns(5)
                
                for i, rec in enumerate(recommendations):
                    with cols[i]:
                        # Display poster image
                        poster_url = f"https://image.tmdb.org/t/p/w342{rec['poster_path']}"
                        st.image(poster_url, use_container_width=True) # img tag in html
                        
                        # Display movie info
                        st.markdown(f"**{rec['title']}**")
                        st.markdown(f"⭐ {rec['vote_average']:.1f}/10")
                        st.markdown(f"🔥 Popularity: {rec['popularity']:.0f}")
            else:
                st.error("Sorry, couldn't generate recommendations for this movie.")
        else:
            st.error(f"❌ Movie '{movie_input}' not found in our database.")
            
            # Show suggestions for similar movie names
            suggestions = [movie for movie in available_movies if movie_input.lower() in movie.lower()][:5]
            if suggestions:
                st.write("Did you mean one of these?")
                for suggestion in suggestions:
                    if st.button(suggestion, key=f"suggestion_{suggestion}"):
                        st.rerun()

if __name__ == "__main__":
    main()
