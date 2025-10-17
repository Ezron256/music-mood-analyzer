import streamlit as st
import lyricsgenius
from textblob import TextBlob

# ====== Your Genius API Token ======
genius = lyricsgenius.Genius("UMJkQR51OtwruWths-9vIvevkNMMn4XJnGkWgFD-6k9IngtfHlA6JLj2Fq-fEnjZ")

st.title("🎵 Music Mood Analyzer")
st.write("Type any song and artist to see its mood!")

# Get user input
song_title = st.text_input("Song title")
artist_name = st.text_input("Artist name (optional)")

if st.button("Analyze Mood"):
    if song_title.strip() == "":
        st.error("Please enter a song title!")
    else:
        song = genius.search_song(song_title, artist_name)
        if song:
            lyrics = song.lyrics
            blob = TextBlob(lyrics)
            polarity = blob.sentiment.polarity

            if polarity > 0.2:
                mood = "😊 Happy / Uplifting"
                color = "green"
            elif polarity < -0.2:
                mood = "😢 Sad / Emotional"
                color = "red"
            else:
                mood = "😐 Neutral / Calm"
                color = "orange"

            st.markdown(f"**Mood result:** <span style='color:{color}'>{mood}</span>", unsafe_allow_html=True)
            st.write("Preview lyrics:")
            st.text(lyrics[:500] + "...")
        else:
            st.error("Couldn't find that song, try again.")
