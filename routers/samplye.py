from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from pymongo import MongoClient
from langchain.messages import AIMessage, HumanMessage
from bson import ObjectId


bot = APIRouter()

# MongoDB setup (for demo; move to config in production)
client = MongoClient("mongodb://localhost:27017/")
db = client["capstone_db"]
conversations_col = db["conversations"]

class Conversation(BaseModel):
    name: str 
    curr_report: str
    prev_report: str
    attr_report: str
    all_fund_names: List[str]

class ConversationDetails(BaseModel):
    conversation_id: str
    fund_name: str
    messages: List[dict]

class ChatDetails(BaseModel):
    conversation_id: str
    messages: List[dict]


@bot.post("/create_conversation")
def create_conversation(conversation: Conversation):
    # Create a conversation in mongodb and get unique id
    conv_dict = conversation.dict()
    conv_dict["messages"] = []
    result = conversations_col.insert_one(conv_dict)
    conv_id = str(result.inserted_id)
    # Fetch all the fund names in curr report (already in all_fund_names)
    # Save conversation in MongoDB (done above)
    return {"id": conv_id, "status": 200, "fund_names": conversation.all_fund_names}


@bot.post("/generate_data")
def generate_data(details: ConversationDetails):
    # Fetch MongoDB conversation with id
    conv = conversations_col.find_one({"_id": ObjectId(details.conversation_id)})
    if not conv:
        return {"error": "Conversation not found", "status": 404}
    # Update Fund Name in MongoDB dict
    conversations_col.update_one({"_id": ObjectId(details.conversation_id)}, {"$set": {"fund_name": details.fund_name}})
    # Make a call to graph start Node to get fund details, compare and gen commentary
    # (Placeholder for actual graph logic)
    commentary = f"Generated commentary for fund {details.fund_name}."  # Replace with real logic
    ai_msg = AIMessage(content=commentary)
    # Convert all the received AI Messages to dict and store in mongodb
    conversations_col.update_one({"_id": ObjectId(details.conversation_id)}, {"$push": {"messages": ai_msg.dict()}})
    # return the final output msg
    return {"msg": commentary, "status": 200}


@bot.post("/chat")
def chat_reply(chat: ChatDetails):
    # Fetch MongoDB conversation with id
    conv = conversations_col.find_one({"_id": ObjectId(chat.conversation_id)})
    if not conv:
        return {"error": "Conversation not found", "status": 404}
    # last human message from chat
    last_human_msg = chat.messages[-1]["content"] if chat.messages else ""
    # wrap into human Message wrapper
    human_msg = HumanMessage(content=last_human_msg)
    # graph.invoke with existing conversation will go to chatbot (placeholder)
    ai_response = f"AI response to: {last_human_msg}"  # Replace with real chatbot logic
    ai_msg = AIMessage(content=ai_response)
    # convert ai response received to dict and store in mongodb
    conversations_col.update_one({"_id": ObjectId(chat.conversation_id)}, {"$push": {"messages": ai_msg.dict()}})
    # return response
    return {"response": ai_response, "status": 200}





