import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import HumanMessage
from pydantic import BaseModel
from starlette.responses import JSONResponse

from agent.agentic_workflow import GraphBuilder
from utils.save_to_document import save_document

load_dotenv()

app = FastAPI(title="AI Travel Planner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str
    model_provider: Literal["groq", "gemini"] = "groq"


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/query")
async def query_travel_agent(query: QueryRequest):
    try:
        print(query)
        graph = GraphBuilder(model_provider=query.model_provider)
        react_app = graph()

        try:
            png_graph = react_app.get_graph().draw_mermaid_png()
            with open("my_graph.png", "wb") as f:
                f.write(png_graph)
            print(f"Graph saved as 'my_graph.png' in {os.getcwd()}")
        except Exception as graph_err:
            print(f"Warning: could not render graph image: {graph_err}")

        messages = {"messages": [HumanMessage(content=query.question)]}
        output = react_app.invoke(messages)

        if isinstance(output, dict) and "messages" in output and output["messages"]:
            final_output = output["messages"][-1].content
        else:
            final_output = str(output)

        try:
            save_document(final_output)
        except Exception as save_err:
            print(f"Warning: could not save travel plan document: {save_err}")

        return {"answer": final_output}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
