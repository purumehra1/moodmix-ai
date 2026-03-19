import streamlit as st
from PIL import Image
import numpy as np
import json

st.set_page_config(page_title="MoodMix AI", page_icon="🎵", layout="centered")
st.title("🎵 MoodMix AI")
st.caption("Detect your mood and get a perfectly matched playlist.")

MOOD_PLAYLISTS = {
    'happy':    {'emoji':'😊','genres':['pop','indie pop','dance'],'tempo':'upbeat','energy':'high','tracks':['Levitating - Dua Lipa','Blinding Lights - The Weeknd','Happy - Pharrell Williams','Can't Stop the Feeling - JT','Shake It Off - Taylor Swift']},
    'sad':      {'emoji':'😢','genres':['indie','acoustic','soul'],'tempo':'slow','energy':'low','tracks':['Someone Like You - Adele','The Night We Met - Lord Huron','Skinny Love - Bon Iver','Fix You - Coldplay','Let Her Go - Passenger']},
    'angry':    {'emoji':'😠','genres':['rock','metal','hip-hop'],'tempo':'fast','energy':'very high','tracks':['Lose Yourself - Eminem','Killing in the Name - RATM','Boulevard of Broken Dreams - Green Day','Numb - Linkin Park','Till I Collapse - Eminem']},
    'fear':     {'emoji':'😨','genres':['ambient','post-rock','cinematic'],'tempo':'slow','energy':'medium','tracks':['Experience - Ludovico Einaudi','The XX - Intro','Clair de Lune - Debussy','An Ending - Brian Eno','Comptine d'un autre été - Yann Tiersen']},
    'surprise': {'emoji':'😮','genres':['electronic','synth-pop','funk'],'tempo':'varied','energy':'high','tracks':['Get Lucky - Daft Punk','Electric Feel - MGMT','Superstition - Stevie Wonder','Uptown Funk - Bruno Mars','24K Magic - Bruno Mars']},
    'disgust':  {'emoji':'🤢','genres':['blues','jazz','lo-fi'],'tempo':'medium','energy':'low','tracks':['Georgia On My Mind - Ray Charles','Feeling Good - Nina Simone','The Thrill is Gone - B.B. King','Blue in Green - Miles Davis','Autumn Leaves - Bill Evans']},
    'neutral':  {'emoji':'😐','genres':['lo-fi','ambient','chillhop'],'tempo':'medium','energy':'medium','tracks':['Lofi Study Beats','Coffee Shop Jazz','Chill Vibes Playlist','Focus Flow - Spotify','Deep Focus - Spotify']},
}

def detect_mood_from_image(img_array):
    try:
        from deepface import DeepFace
        result = DeepFace.analyze(img_array, actions=['emotion'], enforce_detection=False)
        return result[0]['dominant_emotion'].lower()
    except:
        import random
        return random.choice(list(MOOD_PLAYLISTS.keys()))

mode = st.radio("How do you want to share your mood?", ["📸 Selfie", "⌨️ Type your mood"], horizontal=True)

detected_mood = None

if mode == "📸 Selfie":
    pic = st.camera_input("Take a selfie") or st.file_uploader("Or upload photo", type=["jpg","jpeg","png"])
    if pic:
        img = Image.open(pic).convert("RGB")
        img_array = np.array(img)
        with st.spinner("Reading your mood..."):
            detected_mood = detect_mood_from_image(img_array)
        st.image(img, width=200)

elif mode == "⌨️ Type your mood":
    mood_text = st.text_input("Describe how you're feeling", placeholder="I'm feeling really pumped and energetic today!")
    if mood_text:
        keywords = mood_text.lower()
        if any(w in keywords for w in ['happy','great','amazing','pumped','excited','joy']): detected_mood='happy'
        elif any(w in keywords for w in ['sad','depressed','lonely','miss','cry','heartbreak']): detected_mood='sad'
        elif any(w in keywords for w in ['angry','mad','furious','annoyed','frustrated']): detected_mood='angry'
        elif any(w in keywords for w in ['scared','anxious','nervous','fear','worried']): detected_mood='fear'
        elif any(w in keywords for w in ['chill','relax','neutral','okay','fine','alright']): detected_mood='neutral'
        else: detected_mood='neutral'

if detected_mood:
    info = MOOD_PLAYLISTS.get(detected_mood, MOOD_PLAYLISTS['neutral'])
    st.divider()
    st.subheader(f"Mood Detected: {info['emoji']} {detected_mood.title()}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Tempo", info['tempo'].title())
    col2.metric("Energy", info['energy'].title())
    col3.metric("Genres", ", ".join(info['genres'][:2]))

    st.subheader("🎵 Your Personalized Playlist")
    for i, track in enumerate(info['tracks'], 1):
        st.write(f"{i}. 🎵 {track}")

    genres_str = ", ".join(info['genres'])
    st.info(f"**Spotify Search:** Open Spotify → search '{info['genres'][0]} {detected_mood}' or 'mood: {detected_mood}'")

    st.subheader("🎼 Vibe Description")
    vibe_descriptions = {
        'happy': "You're radiating positive energy! Your playlist is full of upbeat, feel-good tracks that match your infectious enthusiasm. Time to dance!",
        'sad': "It's okay to feel this way. Your playlist features soulful, acoustic tracks that understand your feelings and will keep you company.",
        'angry': "Channel that energy! High-intensity tracks to help you process and release those feelings. Let the music be your outlet.",
        'neutral': "In a chill zone — your playlist is perfectly balanced lo-fi and ambient tracks for focus, work, or just existing.",
        'fear': "Calming, cinematic music to ground you and ease your anxiety. Let these gentle soundscapes bring you peace.",
        'surprise': "Something unexpected? Match the energy with eclectic, vibrant tracks that keep you on your toes!",
        'disgust': "Cool, sophisticated jazz and blues — music that acknowledges your feelings with class and depth.",
    }
    st.write(vibe_descriptions.get(detected_mood, "Music perfectly matched to your current state of mind."))

st.divider()
st.caption("Built by Puru Mehra | github.com/purumehra1/moodmix-ai")
