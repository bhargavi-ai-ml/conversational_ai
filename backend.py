import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationSummaryBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

# Load environment variables from .env
load_dotenv(override=True)


def demo_chatbot():

    # Get API key from .env
    api_key = os.getenv("GOOGLE_API_KEY")

    # Debug check
    print("API KEY =", repr(api_key))

    # If key missing
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found in .env file"
        )

    # Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.3
    )

    return llm


def demo_memory():

    llm = demo_chatbot()

    memory = ConversationSummaryBufferMemory(
        llm=llm,
        max_token_limit=1000,
        return_messages=False,
        memory_key="history",
        input_key="input"
    )

    return memory


# Prompt Template
CHAT_PROMPT = PromptTemplate(
    input_variables=["history", "input"],
    template="""
You are a helpful and friendly AI assistant built by BEPEC Solutions.

You remember previous conversations and answer clearly.

Conversation History:
{history}

User: {input}
Assistant:
"""
)


def demo_conversation(input_text, memory):

    try:

        llm = demo_chatbot()

        conversation_chain = ConversationChain(
            llm=llm,
            memory=memory,
            prompt=CHAT_PROMPT,
            verbose=False
        )

        chat_reply = conversation_chain.predict(
            input=input_text
        )

        return chat_reply, memory

    except Exception as e:

        return f"Error: {str(e)}", memory