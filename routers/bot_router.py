from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
import json
import import_ipynb
from tools.mongo import mongo_client
from tools.graph import graph
from bson import ObjectId
from langchain_core.messages import message_to_dict, HumanMessage, messages_from_dict, messages_to_dict

bot = APIRouter()

class Conversation(BaseModel):
    name: str 
    curr_report: str
    prev_report: str
    attr_report: str

class ConversationDetails(BaseModel):
    conversation_id: str
    fund_name: str

class ChatDetails(BaseModel):
    conversation_id: str
    message: str

@bot.post("/create_conversation")
async def create_conversation(conversation: Conversation):
    db = mongo_client.client["fund_assistant"]
    conv_collection = db["conversation"]
    thread_id = str(ObjectId())
    config = {"configurable": {"thread_id": thread_id}}

    # Fetch all the fund names in curr report
    events = []
    initial_state={
        "current_namespace": conversation.curr_report,
        "previous_namespace":conversation.prev_report,
        "attribution_namespace":conversation.attr_report,
        "conversation":"NEW",
        "messages":[],
        "fund_name":"",
        "all_fund_names": []
    }
    
    for event in graph.stream(initial_state, config, stream_mode="updates"):
        events.append(event)

    print(events)

    state = graph.get_state(config)
    all_fund_names = state.values.get("all_fund_names", [])
    conversation_dict = conversation.model_dump()
    conversation_dict["thread_id"] = thread_id
    conversation_dict["conversation"] = state.values.get("conversation", [])
    conversation_dict["all_fund_names"] = all_fund_names

    # Create a conversation in mongodb and get unique id
    result = conv_collection.insert_one(conversation_dict)

    if state.next:
        return {
            "conversation_id": str(result.inserted_id),
            "status": "paused", 
            "next_node": state.next[0], 
            "message": "Waiting for user input.",
            "fund_names": all_fund_names
        }
    
    return {
        "conversation_id": str(result.inserted_id),
        "status": "completed",
        "fund_names": all_fund_names
    }

@bot.post("/resume_conversation")
def resume_conversation(details: ConversationDetails):
    # Fetch MongoDB conversation with id
    db = mongo_client.client["fund_assistant"]
    conv_collection = db["conversation"]
    doc = conv_collection.find_one({"_id": ObjectId(details.conversation_id)})

    # fetch thread id
    thread_id = doc.get("thread_id")
    config = {"configurable": {"thread_id": thread_id}}

    # Make a call to graph start Node to get fund details, compare and gen commentary
    graph.update_state(config, {"fund_name": details.fund_name}, as_node="SELECT_FUND")
    
    events = []
    for event in graph.stream(None, config, stream_mode="updates"):
        events.append(event)
    
    # Convert all the received AI Messages to dict and store in mongodb
    state = graph.get_state(config)
    list_message_dict = [message_to_dict(each) for each in state.values.get("messages", [])]

    # Update Fund Name in MongoDB dict
    update_doc = conv_collection.update_one(
        {"_id": ObjectId(details.conversation_id)},  # Filter by _id
        {"$set": {
            "fund_name": details.fund_name, 
            "messages": list_message_dict, 
            "conversation": state.values.get("conversation", [])
            }
        }  # Fields to update
    )

    response = {}
    for each in list_message_dict:
        print(each)
        key_type = each.get("data").get("name")
        if key_type in ("fund_info", "compare_fund", "gen_commentary"):
            response[key_type] = json.loads(each["data"]["content"])

    # return the final output msg
    return {"status":"completed", **response}

@bot.post("/chat")
def chat_reply(chat: ChatDetails):
    # Fetch MongoDB conversation with id
    db = mongo_client.client["fund_assistant"]
    conv_collection = db["conversation"]
    doc = conv_collection.find_one({"_id": ObjectId(chat.conversation_id)})

    # fetch thread id
    thread_id = doc.get("thread_id")
    config = {"configurable": {"thread_id": thread_id}}

    chat_messages = []

    # last human message from chat
    # wrap in into human Message wrapper
    human_msg = HumanMessage(content=chat.message, name="user")
    chat_messages += message_to_dict(human_msg)

    # graph.invoke with existing conversation will go to chatbot
    state = graph.get_state(config)
    events = []

    if not state.values:
        stream_input = {
            "current_namespace": doc.get("curr_report",""),
            "previous_namespace": doc.get("prev_report",""),
            "attribution_namespace": doc.get("attr_report",""),
            "conversation": doc.get("conversation", "EXISTING"),
            "messages": messages_from_dict(doc.get("messages", [])) + [human_msg],
            "fund_name": doc.get("fund_name",""),
            "all_fund_names": doc.get("all_fund_names",[])
        }
    else:
        stream_input = {
            "messages": [human_msg],
        }
    
    for event in graph.stream(stream_input, config, stream_mode="updates"):
        events.append(event)
    print(events)

    response = {}
    # convert ai response received to dict and store in mongodb
    for event in events:
        for node_name, node_data in event.items():
            list_message_dict = messages_to_dict(node_data["messages"])
            chat_messages += list_message_dict
            response[node_name] = list_message_dict[-1]["data"]["content"]

    update_doc = conv_collection.update_one(
        {"_id": ObjectId(chat.conversation_id)},  # Filter by _id
        {"$set": {
            "messages": doc.get("messages",[]) + chat_messages, 
            }
        }  # Fields to update
    )

    # return response.
    return {
        "status": 200,
        **response
    }





