import os
from typing import Any, Literal, Optional

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, ConfigDict, Field

from utils.config_loader import load_config

load_dotenv()


class ConfigLoader:
    def __init__(self):
        print("loading config......")
        self.config = load_config()

    def __getitem__(self, key):
        return self.config[key]


class ModelLoader(BaseModel):
    model_provider: Literal["groq", "gemini"] = "groq"
    config: Optional[ConfigLoader] = Field(default=None, exclude=True)

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def model_post_init(self, __context: Any) -> None:
        self.config = ConfigLoader()

    def load_llm(self):
        """Load and return the LLM model."""
        print("llm loading....")
        print(f"model from provider: {self.model_provider}")
        if self.model_provider == "groq":
            print("Loading LLM from groq...")
            groq_api_key = os.getenv("GROQ_API_KEY")
            if not groq_api_key:
                raise ValueError("GROQ_API_KEY is not set in the environment.")
            model_name = self.config["llm"]["groq"]["model_name"]
            llm = ChatGroq(
                model=model_name,
                api_key=groq_api_key,
                temperature=0,
                reasoning_effort="low",
                reasoning_format="hidden",
            )
        elif self.model_provider == "gemini":
            print("Loading LLM from gemini...")
            gemini_api_key = os.getenv("GEMINI_API_KEY")
            if not gemini_api_key:
                raise ValueError("GEMINI_API_KEY is not set in the environment.")
            model_name = self.config["llm"]["gemini"]["model_name"]
            llm = ChatOpenAI(
                model=model_name,
                api_key=gemini_api_key,
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            )
        else:
            raise ValueError(f"Unsupported model provider: {self.model_provider}")

        return llm
