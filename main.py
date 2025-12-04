import time
import streamlit as st

def stream_text(text, delay=0.05):
    for word in text.split(" "):
        yield word + " "
        time.sleep(delay)

st.write_stream(stream_text("Innamorarsi è la normalità,"))

st.write_stream(stream_text("è sia bellezza che libertà,"))

st.write_stream(stream_text("perchè fa venire il batti-"))

st.write_stream(stream_text("-cuore;"))

st.write_stream(stream_text("ma può essere una sensazione di"))

st.write_stream(stream_text("ansia"))
