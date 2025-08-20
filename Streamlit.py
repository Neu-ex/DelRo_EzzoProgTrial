import streamlit as st
import requests



#Langflow URL to connect to:
LANGFLOW_URL = "http://localhost:7860/api/v1/run"
FLOW_ID = "697fe1a4-efd6-43ea-9915-bc8be0169036"

#Simple title for browser
st.set_page_config(page_title="Ezzogenics Chatbot", page_icon="🤖", layout="centered")


st.title("Ezzogenics Chatbot")
st.write("I'm here to answer your query from data uploaded to my database.")


if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display chat messages
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

#User input
if prompt := st.chat_input("Type your message..."):
    #Save user message for history
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    
    payload = {
        "input_value": prompt,
        "output_type": "chat",
        "input_type": "chat"
    }
    #Simple loading mechanism
    with st.spinner("⏳ We are working with it"):
        #Chatbot response, retrieved from langflow url
        response = requests.post(f"{LANGFLOW_URL}/{FLOW_ID}", json=payload)
        data = response.json()
    try:
        bot_reply = data["outputs"][0]["outputs"][0]["outputs"]["message"]["message"]
    except KeyError:
        bot_reply = "I'm sorry I don't know"


    # Save bot reply
    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(bot_reply)




