import streamlit as st 

st.set_page_config(page_title="automatic caption system")

st.header("AI-powered Automatic Video Captioning")

task = ["Youtube Video URL ","Custom Video"]
radio = st.radio(options=task,label="Select Task",horizontal=True,)

def check_url(url):
    if url.startswith("https://youtu.be/"):
        return True
    return False

if radio == task[0]:
    url = st.text_input(label = "youtube Video URL",placeholder="YouTube Video URL",type= "default")
    if url != None and  url != "":
        check_valid = check_url(url)
        if check_valid:
            pass
        else:
            st.error("Please provide Valid YouTube URL")

else:
    file = st.file_uploader(label="Upload Video",type=["mp4"])
    if file != None:
        st.info(file.name)

