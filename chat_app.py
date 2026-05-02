import streamlit as st 

def generate_response(user_input):
    if "hello" in user_input.lower():
        return "Hi"
    elif "name" in user_input.lower():
        return "I'm a simple bot"
    else:
        return "I don't understand yet"

st.title("Chat App")

if "messages" not in st.session_state:
    st.session_state.messages = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    response = generate_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
    st.rerun()

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()