from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory
import os
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0.8)
memory_store = {}

def get_memory(session_id):
    if session_id not in memory_store:
        memory_store[session_id] = ConversationBufferMemory(return_messages=True)
    return memory_store[session_id]

template = """
You are a creative storyteller. Continue the following story and present 3 new choices.

Story so far:
{story}

User just chose:
{user_choice}

Continue the tale, then list 3 unique choices the user can make next.
"""

prompt = ChatPromptTemplate.from_template(template)

def generate_story(previous_text, user_choice, session_id="default"):
    memory = get_memory(session_id)
    messages = prompt.format_messages(story=previous_text, user_choice=user_choice)
    memory.chat_memory.add_user_message(f"{user_choice}")
    response = llm(messages)
    memory.chat_memory.add_ai_message(response.content)
    return {"story": response.content}
