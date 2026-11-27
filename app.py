import streamlit as st
import requests

# create the title for the page
st.title("🤝 Your Personal Assistant")

# add subheader
st.subheader("What can your personal assistant do?")

# create a list of what your assistant can do
st.markdown("""
            1. Answer questions on various topics.   
            2. Arrange Calendar events and meetings.  
            3. Read your emails and send replies, can even summarize them for you.
            4. Manage your tasks and to-do lists.
            5. Take quick notes for you.
            6. Track your expenses and budgeting.
            """)

# add chats subheader
st.subheader("💬 Chat with your assistant")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input()

      
# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        # append the user message to message history
        st.session_state.messages.append({"role": "user", "content": user_message})
    
    # send the user message to the n8n webhook
    response = requests.post(
       "https://rkn8n5.app.n8n.cloud/webhook/ef55f48a-b4a6-4518-a045-832ee00fd812",  # replace with your n8n webhook URL
        json={"message": user_message}
    )
    
    # get the AI response from webhook
    
    # get the AI response from webhook
    response_data = response.json()
    
    # Check if n8n returned a list (which it usually does) or a dictionary
    if isinstance(response_data, list):
        # If it's a list, grab the first item, then get the 'output' key
        ai_response = response_data[0].get("output", "No output found in list")
    elif isinstance(response_data, dict):
        # If it's a dictionary, just get the 'output' key
        ai_response = response_data.get("output", "No output found in dict")
    else:
        ai_response = "Unexpected data format from n8n."

    # Final safety check
    if not ai_response:
        ai_response = "No response received."    
    # If it's still None or empty, force it to a string
    if not ai_response:
        ai_response = "No response received."    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        # append the AI response to message history
        st.session_state.messages.append({"role": "assistant", "content": ai_response})