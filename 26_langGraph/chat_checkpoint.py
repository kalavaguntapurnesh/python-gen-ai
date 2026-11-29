import os
from typing_extensions import TypedDict
from typing import Annotated
from urllib.parse import quote_plus
from dotenv import load_dotenv
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver


load_dotenv()

llm = init_chat_model(
    model="gpt-4.1-mini",
    model_provider = "openai"
)

class State(TypedDict):
    messages : Annotated[list, add_messages]
    

def chatbot(state : State):
    # print("\n\n\nInside chatbot node", state)
    response = llm.invoke(state.get("messages"))
    return {"messages" : [response]}


def samplenode(state : State):
    print("\n\n\nInside sample node", state)
    return {"messages" : ["Sample message Appended"]}
    


graph_builder = StateGraph(State)


graph_builder.add_node("chatbot", chatbot)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)


graph = graph_builder.compile()


def compile_graph_with_checkpointer(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)

mongo_username = quote_plus(os.environ["MONGO_INITDB_ROOT_USERNAME"])
mongo_password = quote_plus(os.environ["MONGO_INITDB_ROOT_PASSWORD"])
DB_URI = f"mongodb://{mongo_username}:{mongo_password}@[::1]:27017/?authSource=admin"

with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph_with_checkpointer = compile_graph_with_checkpointer(checkpointer=checkpointer)
    
    config = {
    "configurable" : {
        "thread_id" : "purnesh"
    }}
    
    updated_state = graph_with_checkpointer.invoke(
    State({"messages" : ["Hey, what is my name ?"]}),
    config,
    )

    print(f"\n\nUpdated State is : {updated_state}")
    
    








