from logging import config
import os
from dotenv import load_dotenv
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field
from utils import config_loader
from utils.config_loader import load_config
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI



class ConfigLoader:
    def __init__(self):
        print(f"loading config......")
        self.config=load_config()

    def __getitem__(self,key):
        return self.config[key]

class ModelLoader(BaseModel):
    model_provider: Literal["groq","gemini"]="groq"
    config: Optional[ConfigLoader]=Field(default=None , exclude =True)

    def model_post_init(self,__context: Any)->None:
        self.config=ConfigLoader()

    class Config:
        arbitary_types_allowed=True

    def load_llm(self):
        """Load and return the LLm Model"""
        print("llm loading....")
        print(f"model from provider: {self.model_provider}")
        