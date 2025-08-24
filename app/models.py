"""
Data models for the Prompt Enhancer Bot
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum

class PromptStyle(str, Enum):
    """Enum for different prompt enhancement styles"""
    DETAILED = "detailed"
    CONCISE = "concise"
    CREATIVE = "creative"
    TECHNICAL = "technical"
    ACADEMIC = "academic"
    CASUAL = "casual"

class TargetModel(str, Enum):
    """Enum for target AI models"""
    GPT = "gpt"
    CLAUDE = "claude"
    GEMINI = "gemini"
    LLAMA = "llama"
    MISTRAL = "mistral"
    GENERAL = "general"

class PromptRequest(BaseModel):
    """Request model for prompt enhancement"""
    prompt: str = Field(..., description="The original prompt to enhance")
    context: Optional[str] = Field(None, description="Additional context for the prompt")
    target_model: Optional[TargetModel] = Field(TargetModel.GENERAL, description="Target AI model")
    style: Optional[PromptStyle] = Field(PromptStyle.DETAILED, description="Enhancement style")
    max_length: Optional[int] = Field(500, description="Maximum length of enhanced prompt")

class EnhancementTechnique(BaseModel):
    """Model for enhancement techniques applied"""
    name: str
    description: str
    applied: bool

class PromptComponent(BaseModel):
    """Model for individual prompt components"""
    type: str
    content: str
    importance: str

class PromptResponse(BaseModel):
    """Response model for enhanced prompts"""
    original_prompt: str
    enhanced_prompt: str
    improvements: List[str]
    techniques_applied: List[EnhancementTechnique]
    components: List[PromptComponent]
    metadata: Dict[str, Any] = Field(default_factory=dict)
    score: float = Field(..., ge=0.0, le=10.0, description="Quality score of enhancement")
    json_format: Dict[str, Any]

class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    detail: Optional[str] = None
    code: Optional[int] = None
