import streamlit as st
from google import genai
cilent=genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# 1. Connect to the AI
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# 2. Page Title
st.title("My College AI Chatbot")
st.write("Ask me anything!")

# 3. Remember past messages in the chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Show old messages on the screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Box for the user to type a new message
if prompt := st.chat_input("Type your message here..."):
    # Show user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI's reply
    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        st.markdown(response.text)
        
    # Save AI's reply
    st.session_state.messages.append({"role": "assistant", "content": response.text})
