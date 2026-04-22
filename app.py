import streamlit as st
import requests

# Page Config
st.set_page_config(page_title="Personal Assistant", page_icon="🤝")
st.title("🤝 Your Personal Assistant")

st.subheader("What can your personal assistant do?")
st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
""")

# Session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box
user_message = st.chat_input("Type your message here...")

if user_message:
    # 1. Display User Message
    with st.chat_message("user"):
        st.markdown(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})
    
    # 2. n8n Configuration
    # Note: Use /webhook/ for production or /webhook-test/ for manual testing
    url = "http://localhost:5678/webhook/9ba65113-0a24-4ef8-8e09-3ec1031062f7"
    payload = {"message": user_message}
    
    with st.spinner("Assistant is thinking..."):
        try:
            response = requests.post(url, json=payload)
            
            if response.status_code == 200:
                json_data = response.json()
                
                # Safely extract the output text
                if isinstance(json_data, list) and len(json_data) > 0:
                    ai_response = json_data[0].get("output", "I processed the request but found no text output.")
                else:
                    ai_response = "Received unexpected data format from assistant."
            
            elif response.status_code == 404:
                ai_response = "Error: Webhook not found. Make sure the workflow is Active in n8n."
            else:
                ai_response = f"Error {response.status_code}: Could not reach the assistant."

        except Exception as e:
            ai_response = f"Connection Error: Is n8n running locally? ({e})"

    # 3. Display Assistant Response
    with st.chat_message("assistant"):
        st.markdown(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})