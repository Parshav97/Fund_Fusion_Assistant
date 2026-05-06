from fastapi import APIRouter, File, UploadFile, BackgroundTasks
from pydantic import BaseModel
from typing import Annotated, List
import string
import random
import os
import shutil

import import_ipynb
from tools.ingestion import pdf_ingestions

files = APIRouter()

def generate_random_string(length=6):
    # Define the allowed characters: letters + digits
    characters = string.ascii_lowercase + string.digits
    
    # Generate the random string
    random_str = ''.join(random.choice(characters) for _ in range(length))
    return random_str


@files.post("/upload/")
async def upload(
    background_tasks: BackgroundTasks,
    current_report: UploadFile = File(...),
    previous_report: UploadFile = File(...),
    attribution_report: UploadFile = File(...),
    ):

    current_report.filename= "_".join([generate_random_string()]  + current_report.filename.lower().split(" "))
    previous_report.filename= "_".join([generate_random_string()]  + previous_report.filename.lower().split(" "))
    attribution_report.filename= "_".join([generate_random_string()]  + attribution_report.filename.lower().split(" "))

    with open(f"./docs/{current_report.filename}", "wb") as buffer:
        shutil.copyfileobj(current_report.file, buffer)

    with open(f"./docs/{previous_report.filename}", "wb") as buffer:
        shutil.copyfileobj(previous_report.file, buffer)

    with open(f"./docs/{attribution_report.filename}", "wb") as buffer:
        shutil.copyfileobj(attribution_report.file, buffer)

    curr_report = os.getcwd() + "\\docs\\" + current_report.filename
    prev_report = os.getcwd() + "\\docs\\" + previous_report.filename
    attr_report = os.getcwd() + "\\docs\\" + attribution_report.filename

    background_tasks.add_task(pdf_ingestions, curr_report, prev_report, attr_report)

    return {
        "message":"All Reports Have Been Successfully Uploaded and Data Ingestion Has Started", 
        "status": 200, 
        "curr_namespace": current_report.filename,
        "prev_namespace": previous_report.filename,
        "attr_namespace": attribution_report.filename,
    }

    
