import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generating
from PIL import Image


st.title("Note summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzes")
st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader("Upload the photo of your note",
                     type=['png','jpeg','jpg'],
                     accept_multiple_files=True)
    st.subheader("Uploaded images")

    
    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
    
    #converting file for gemini
    pil_images = [];
    for img in images:
        pil_img = Image.open(img);
        pil_images.append(pil_img);
    
    selected_option = st.selectbox("Select difficulties of your Quiz",
                 ('Easy','Medium','Hard'),
                 index=None)
    
    # if selected_option:
    #     st.markdown(f"You selected :green[**{selected_option}**] as difficulty of your quiz")
    # else:
    #     st.error("You Must select a  difficulty")


    pressed = st.button("Click here to initiate AI", type="primary")



if pressed:
    if not images:
        st.error("No image uploaded yet")
    if not selected_option:
        st.error("You Must select a  difficulty")
    if images and selected_option:
        #Note
        with st.container(border=True):
            st.subheader("Your Note")
            with st.spinner("AI is writing for you..."):
                generate_note = note_generator(pil_images)
                st.markdown(generate_note)

        #Audio Transcript
        with st.container(border=True):
            st.subheader("Audio Transcript")
            with st.spinner("AI is generating audio transcript for you..."):
                generate_note = generate_note.replace("*","")
                generate_note = generate_note.replace("#","")
                generate_note = generate_note.replace("'","")
                generate_note = generate_note.replace("(","")
                generate_note = generate_note.replace(")","")

                audio_transcript = audio_transcription(generate_note)
                st.audio(audio_transcript)
        
        #Quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) Level")
            with st.spinner("AI is generating quizzes for you..."):
                generate_quiz = quiz_generating(pil_images, selected_option);
                st.markdown(generate_quiz)

    