import time
import streamlit as st
from services.api import chat_with_agent

st.title('Whatsapp Chat Agent Simulation')

# "session_state_object:", st.session_state

thread_id = st.text_input('WhatsApp Number (thread_id)')


if 'messages' not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input('Type a message'):
    with st.chat_message('user'):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner('Agent Typing...', show_time=True):
        response = chat_with_agent(thread_id, prompt)

    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

# with :
#     time.sleep(5)
# st.success('Done')