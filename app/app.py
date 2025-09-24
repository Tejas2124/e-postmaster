import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from typing import Annotated
from fastapi import  FastAPI
from pydantic import BaseModel, Field
from googleapiclient.model import BaseModel
from pipeline.inference import predict_email
import logging
logging.getLogger("uvicorn.access").disabled = False



app = FastAPI()
MODEL_VERSION = "1.0.0"

class Input(BaseModel):
    reply : Annotated[str, Field(...,description="email reply")]


# root path
@app.get("/")
def hello():
    return {'message': "Let's make some predictions on your mails"}


# Health check
@app.get("/health")
def health_check():
    return {"status" : "Ok",
            "Model":"name of model",
            "version": MODEL_VERSION}


#   Prediction API
@app.post("/predict")
def predict_mail(data):
    content = data
    ans  = predict_email(content)
    print(ans)
    return ans






