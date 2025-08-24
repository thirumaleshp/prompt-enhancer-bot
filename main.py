"""
Prompt Enhancer Bot - A FastAPI application that enhances user prompts
and returns them in a structured JSON format.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, Dict, List
import os
from dotenv import load_dotenv
from app.prompt_enhancer import PromptEnhancer
from app.models import PromptRequest, PromptResponse

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Prompt Enhancer Bot",
    description="Enhance your prompts with AI-powered suggestions",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize the prompt enhancer
enhancer = PromptEnhancer()

@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    return FileResponse("templates/index.html")

@app.post("/api/enhance", response_model=PromptResponse)
async def enhance_prompt(request: PromptRequest):
    """
    Enhance a user prompt and return structured improvements
    """
    try:
        # Enhance the prompt
        enhanced_result = await enhancer.enhance_prompt(
            prompt=request.prompt,
            context=request.context,
            target_model=request.target_model,
            style=request.style
        )
        
        return enhanced_result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "prompt-enhancer-bot"}

@app.get("/api/examples")
async def get_examples():
    """Get example prompts for demonstration"""
    return {
        "examples": [
            {
                "original": "Write a story about a dog",
                "category": "creative_writing"
            },
            {
                "original": "Explain quantum physics",
                "category": "educational"
            },
            {
                "original": "Create a Python function",
                "category": "coding"
            },
            {
                "original": "Analyze this data",
                "category": "analysis"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
