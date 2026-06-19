import streamlit as st
import anthropic
from dotenv import load_dotenv




load_dotenv() # charge la clé api depuis .env

client = anthropic.Client() # créer un client pour interagir avec l'API d'Anthropic



with open("document.txt", "r", encoding="utf-8") as f:
    document_content = f.read()


system_prompt = f"""Tu es un assistant IA qui répond aux questions des utilisateurs en utilisant le contenu du document ci-dessous 
Si la réponse à la question n'est pas dans le document, réponds "Je ne sais pas".

DOCUMENT : 
{document_content}
"""

st.title("Mon deuxieme chatbot IA")
st.caption("Je réponds aux questions en utilisant le contenu du document.txt")




if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.text_input("Posez votre question ici :")

if question:
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)
    
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=system_prompt,
        messages=st.session_state.messages
    )



    answer = response.content[0].text

    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.write(answer)