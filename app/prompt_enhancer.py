"""
Core prompt enhancement logic using Hugging Face models
"""

import os
import json
import asyncio
import aiohttp
from typing import Optional, Dict, List, Any
from app.models import (
    PromptResponse, 
    EnhancementTechnique, 
    PromptComponent,
    PromptStyle,
    TargetModel
)

class PromptEnhancer:
    """Main class for prompt enhancement using Hugging Face API"""
    
    def __init__(self):
        self.hf_token = os.getenv("HUGGINGFACE_TOKEN")
        if not self.hf_token:
            raise ValueError("HUGGINGFACE_TOKEN environment variable must be set for API access.")
        self.api_url = "https://api-inference.huggingface.co/models/"
        
        # Free models available on Hugging Face
        self.models = {
            "text_generation": "mistralai/Mistral-7B-Instruct-v0.2",
            "text2text": "google/flan-t5-large",
            "summarization": "facebook/bart-large-cnn"
        }
        
        self.enhancement_techniques = [
            {
                "name": "Clarity Enhancement",
                "description": "Make the prompt clearer and more specific",
                "keywords": ["specific", "clear", "precise", "detailed", "explicit"]
            },
            {
                "name": "Context Addition",
                "description": "Add relevant context to improve understanding",
                "keywords": ["context", "background", "situation", "scenario", "environment"]
            },
            {
                "name": "Structure Optimization",
                "description": "Organize the prompt in a logical structure",
                "keywords": ["structure", "format", "organize", "sequence", "flow"]
            },
            {
                "name": "Goal Specification",
                "description": "Clearly define the expected output",
                "keywords": ["output", "result", "goal", "objective", "deliverable"]
            },
            {
                "name": "Example Inclusion",
                "description": "Add examples to illustrate the request",
                "keywords": ["example", "sample", "instance", "case", "illustration"]
            },
            {
                "name": "Constraint Definition",
                "description": "Specify limitations and requirements",
                "keywords": ["constraint", "requirement", "limit", "must", "should"]
            },
            {
                "name": "Audience Adaptation",
                "description": "Tailor the prompt for the target audience",
                "keywords": ["audience", "user", "reader", "viewer", "target"]
            }
        ]
    
    async def enhance_prompt(
        self, 
        prompt: str, 
        context: Optional[str] = None,
        target_model: Optional[TargetModel] = TargetModel.GENERAL,
        style: Optional[PromptStyle] = PromptStyle.DETAILED
    ) -> PromptResponse:
        """
        Enhance a prompt using AI models
        """
        try:
            # Analyze the original prompt
            analysis = self._analyze_prompt(prompt)
            
            # Generate enhanced prompt using Hugging Face
            enhanced_prompt = await self._generate_enhanced_prompt(
                prompt, context, target_model, style
            )
            
            # Identify improvements made
            improvements = self._identify_improvements(prompt, enhanced_prompt)
            
            # Determine which techniques were applied
            techniques_applied = self._get_applied_techniques(enhanced_prompt)
            
            # Break down prompt into components
            components = self._extract_components(enhanced_prompt)
            
            # Calculate quality score
            score = self._calculate_score(prompt, enhanced_prompt, techniques_applied)
            
            # Create structured JSON format
            json_format = self._create_json_format(
                enhanced_prompt, components, techniques_applied, analysis
            )
            
            return PromptResponse(
                original_prompt=prompt,
                enhanced_prompt=enhanced_prompt,
                improvements=improvements,
                techniques_applied=techniques_applied,
                components=components,
                metadata={
                    "original_length": len(prompt),
                    "enhanced_length": len(enhanced_prompt),
                    "target_model": target_model,
                    "style": style,
                    "analysis": analysis
                },
                score=score,
                json_format=json_format
            )
            
        except Exception as e:
            # Fallback to rule-based enhancement if API fails
            return self._fallback_enhancement(prompt, context, style)
    
    async def _generate_enhanced_prompt(
        self, 
        prompt: str, 
        context: Optional[str],
        target_model: TargetModel,
        style: PromptStyle
    ) -> str:
        """Generate enhanced prompt using Hugging Face API"""
        
        # Create the instruction for the model
        instruction = self._create_enhancement_instruction(prompt, context, target_model, style)
        
        # Try using Hugging Face API
        try:
            headers = {"Authorization": f"Bearer {self.hf_token}"}
            
            # Use FLAN-T5 for text enhancement
            api_endpoint = f"{self.api_url}{self.models['text2text']}"
            
            payload = {
                "inputs": instruction,
                "parameters": {
                    "max_length": 600,
                    "temperature": 0.6,
                    "top_p": 0.9,
                    "do_sample": True
                }
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(api_endpoint, headers=headers, json=payload) as response:
                    if response.status == 200:
                        result = await response.json()
                        if isinstance(result, list) and len(result) > 0:
                            return result[0].get("generated_text", self._rule_based_enhancement(prompt, style))
                    
                    # Fallback to rule-based enhancement
                    return self._rule_based_enhancement(prompt, style)
                    
        except Exception as e:
            # If API fails, use rule-based enhancement
            return self._rule_based_enhancement(prompt, style)
    
    def _create_enhancement_instruction(
        self, 
        prompt: str, 
        context: Optional[str],
        target_model: TargetModel,
        style: PromptStyle
    ) -> str:
        """Create instruction for the enhancement model"""
        
        style_instructions = {
            PromptStyle.DETAILED: "Transform this prompt into a comprehensive, well-structured request with clear objectives, specific requirements, and expected outcomes. Make it detailed and actionable.",
            PromptStyle.CONCISE: "Make this prompt concise, clear, and to the point while maintaining all essential information and removing unnecessary words.",
            PromptStyle.CREATIVE: "Enhance this prompt to be more creative, imaginative, and inspiring. Add elements that encourage innovative thinking and unique approaches.",
            PromptStyle.TECHNICAL: "Transform this prompt into a technically precise specification with clear technical requirements, constraints, and technical terminology.",
            PromptStyle.ACADEMIC: "Enhance this prompt to follow academic writing standards with formal language, clear research objectives, and scholarly structure.",
            PromptStyle.CASUAL: "Make this prompt more conversational and friendly while maintaining clarity and effectiveness."
        }
        
        instruction = f"""Enhance this prompt: '{prompt}'

Style: {style_instructions.get(style, 'detailed')}
Target Model: {target_model}

Requirements:
- Make it more specific and actionable
- Add clear structure and organization
- Include relevant context and examples
- Define clear objectives and expected outcomes
- Ensure it's easy to understand and follow

Enhanced prompt:"""
        
        if context:
            instruction += f"\n\nAdditional Context: {context}"
        
        return instruction
    
    def _rule_based_enhancement(self, prompt: str, style: PromptStyle) -> str:
        """Rule-based prompt enhancement as fallback"""
        
        enhanced = prompt
        
        # Add clarity
        if not any(word in prompt.lower() for word in ["please", "can you", "i want", "help me", "create", "generate"]):
            enhanced = f"Please {enhanced}"
        
        # Add structure based on style
        if style == PromptStyle.DETAILED:
            components = []
            
            # Add task specification
            components.append(f"Task: {enhanced}")
            
            # Add requirements
            if "create" in prompt.lower() or "write" in prompt.lower() or "generate" in prompt.lower():
                components.append("Requirements: Provide a comprehensive, well-structured, and professional response")
            
            # Add output format
            components.append("Output Format: Clear, organized, easy to understand, and actionable")
            
            # Add constraints
            if "code" in prompt.lower() or "function" in prompt.lower():
                components.append("Constraints: Follow best practices, include proper documentation, and ensure code quality")
            
            # Add examples if appropriate
            if "explain" in prompt.lower() or "describe" in prompt.lower():
                components.append("Include: Relevant examples, practical applications, and step-by-step explanations")
            
            enhanced = "\n".join(components)
            
        elif style == PromptStyle.CONCISE:
            # Remove unnecessary words and make it direct
            unnecessary = ["please", "can you", "could you", "would you", "i want", "i need", "kindly"]
            for word in unnecessary:
                enhanced = enhanced.lower().replace(word, "").strip()
            enhanced = enhanced[0].upper() + enhanced[1:] if enhanced else enhanced
            
        elif style == PromptStyle.CREATIVE:
            enhanced = f"Creative Challenge: {enhanced}\n\nApproach this with imagination, innovation, and outside-the-box thinking. Be creative, unique, and inspire new perspectives."
            
        elif style == PromptStyle.TECHNICAL:
            enhanced = f"Technical Specification: {enhanced}\n\nProvide precise, accurate, and technically sound solutions with clear technical requirements and constraints."
            
        elif style == PromptStyle.ACADEMIC:
            enhanced = f"Academic Research Query: {enhanced}\n\nProvide scholarly, well-researched, and formally structured response with appropriate academic language and references where applicable."
            
        elif style == PromptStyle.CASUAL:
            enhanced = f"Hey! {enhanced}\n\nKeep it friendly and conversational while being helpful and clear. Thanks!"
        
        return enhanced
    
    def _analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """Analyze the original prompt"""
        
        analysis = {
            "length": len(prompt),
            "word_count": len(prompt.split()),
            "has_question": "?" in prompt,
            "has_context": len(prompt) > 50,
            "clarity_score": self._calculate_clarity(prompt),
            "completeness": self._check_completeness(prompt),
            "prompt_type": self._identify_prompt_type(prompt),
            "complexity": self._assess_complexity(prompt),
            "action_verbs": self._identify_action_verbs(prompt),
            "specificity": self._assess_specificity(prompt)
        }
        
        return analysis
    
    def _calculate_clarity(self, prompt: str) -> float:
        """Calculate clarity score of the prompt"""
        
        score = 5.0  # Base score
        
        # Check for clear action words
        action_words = ["create", "write", "explain", "analyze", "generate", "build", "design", "develop", "implement"]
        if any(word in prompt.lower() for word in action_words):
            score += 2.0
        
        # Check for specificity
        if len(prompt.split()) > 5:
            score += 1.0
        
        # Check for structure
        if "," in prompt or "." in prompt:
            score += 1.0
        
        # Check for ambiguity
        ambiguous_words = ["something", "stuff", "thing", "whatever", "maybe", "possibly"]
        if any(word in prompt.lower() for word in ambiguous_words):
            score -= 2.0
        
        # Check for clear objectives
        objective_words = ["goal", "objective", "purpose", "aim", "target"]
        if any(word in prompt.lower() for word in objective_words):
            score += 1.0
        
        return min(max(score, 0.0), 10.0)
    
    def _assess_complexity(self, prompt: str) -> str:
        """Assess the complexity of the prompt"""
        word_count = len(prompt.split())
        if word_count < 5:
            return "simple"
        elif word_count < 15:
            return "moderate"
        elif word_count < 30:
            return "complex"
        else:
            return "very_complex"
    
    def _identify_action_verbs(self, prompt: str) -> List[str]:
        """Identify action verbs in the prompt"""
        action_verbs = ["create", "write", "explain", "analyze", "generate", "build", "design", "develop", "implement", "solve", "calculate", "describe"]
        found_verbs = [verb for verb in action_verbs if verb in prompt.lower()]
        return found_verbs
    
    def _assess_specificity(self, prompt: str) -> str:
        """Assess the specificity of the prompt"""
        specific_indicators = ["specific", "exact", "precise", "detailed", "particular", "concrete"]
        if any(indicator in prompt.lower() for indicator in specific_indicators):
            return "high"
        elif len(prompt.split()) > 10:
            return "medium"
        else:
            return "low"
    
    def _check_completeness(self, prompt: str) -> str:
        """Check if the prompt is complete"""
        
        if len(prompt.split()) < 3:
            return "incomplete"
        elif len(prompt.split()) < 10:
            return "basic"
        elif len(prompt.split()) < 20:
            return "moderate"
        else:
            return "complete"
    
    def _identify_prompt_type(self, prompt: str) -> str:
        """Identify the type of prompt"""
        
        prompt_lower = prompt.lower()
        
        if any(word in prompt_lower for word in ["code", "function", "program", "script", "algorithm"]):
            return "coding"
        elif any(word in prompt_lower for word in ["write", "story", "essay", "article", "content"]):
            return "writing"
        elif any(word in prompt_lower for word in ["explain", "what", "how", "why", "describe"]):
            return "explanation"
        elif any(word in prompt_lower for word in ["analyze", "evaluate", "compare", "assess"]):
            return "analysis"
        elif any(word in prompt_lower for word in ["create", "generate", "design", "build"]):
            return "creation"
        elif any(word in prompt_lower for word in ["calculate", "solve", "compute", "math"]):
            return "calculation"
        else:
            return "general"
    
    def _identify_improvements(self, original: str, enhanced: str) -> List[str]:
        """Identify improvements made to the prompt"""
        
        improvements = []
        
        if len(enhanced) > len(original):
            improvements.append("Added more detail and context")
        
        if "\n" in enhanced and "\n" not in original:
            improvements.append("Improved structure with clear sections")
        
        if ":" in enhanced and ":" not in original:
            improvements.append("Added clear labels and organization")
        
        if any(word in enhanced.lower() for word in ["requirements", "constraints", "format", "objective"]):
            improvements.append("Specified clear requirements and objectives")
        
        if enhanced.count(".") > original.count("."):
            improvements.append("Improved sentence structure and clarity")
        
        if any(word in enhanced.lower() for word in ["example", "sample", "instance"]):
            improvements.append("Added examples for better understanding")
        
        if any(word in enhanced.lower() for word in ["goal", "purpose", "aim", "target"]):
            improvements.append("Defined clear goals and expected outcomes")
        
        if not improvements:
            improvements.append("Refined for better clarity and structure")
        
        return improvements
    
    def _get_applied_techniques(self, enhanced_prompt: str) -> List[EnhancementTechnique]:
        """Determine which enhancement techniques were applied"""
        
        applied = []
        enhanced_lower = enhanced_prompt.lower()
        
        for technique in self.enhancement_techniques:
            # Check if any keywords are present in the enhanced prompt
            if any(keyword in enhanced_lower for keyword in technique["keywords"]):
                applied.append(EnhancementTechnique(
                    name=technique["name"],
                    description=technique["description"],
                    applied=True
                ))
        
        # Always include at least one technique
        if not applied:
            applied.append(EnhancementTechnique(
                name="General Enhancement",
                description="Overall improvement of prompt quality and structure",
                applied=True
            ))
        
        return applied
    
    def _extract_components(self, enhanced_prompt: str) -> List[PromptComponent]:
        """Extract components from the enhanced prompt"""
        
        components = []
        
        # Split by common separators
        parts = enhanced_prompt.split("\n") if "\n" in enhanced_prompt else [enhanced_prompt]
        
        for part in parts:
            part = part.strip()
            if not part:
                continue
            
            # Identify component type
            if ":" in part:
                label, content = part.split(":", 1)
                comp_type = label.strip().lower()
                comp_content = content.strip()
            else:
                comp_type = "main"
                comp_content = part
            
            # Determine importance based on component type
            importance_map = {
                "task": "high",
                "main": "high", 
                "requirement": "high",
                "objective": "high",
                "goal": "high",
                "output": "medium",
                "format": "medium",
                "constraint": "medium",
                "example": "low",
                "note": "low"
            }
            
            importance = importance_map.get(comp_type, "medium")
            
            components.append(PromptComponent(
                type=comp_type,
                content=comp_content,
                importance=importance
            ))
        
        return components if components else [
            PromptComponent(
                type="main",
                content=enhanced_prompt,
                importance="high"
            )
        ]
    
    def _calculate_score(
        self, 
        original: str, 
        enhanced: str, 
        techniques: List[EnhancementTechnique]
    ) -> float:
        """Calculate quality score of the enhancement"""
        
        score = 5.0  # Base score
        
        # Score based on improvement in length (but not too much)
        length_ratio = len(enhanced) / max(len(original), 1)
        if 1.5 <= length_ratio <= 3.0:
            score += 2.0
        elif length_ratio > 3.0:
            score += 1.0
        
        # Score based on techniques applied
        score += min(len(techniques) * 0.8, 3.0)
        
        # Score based on structure
        if "\n" in enhanced:
            score += 1.0
        if ":" in enhanced:
            score += 1.0
        
        # Score based on content quality
        if any(word in enhanced.lower() for word in ["requirement", "objective", "goal", "example"]):
            score += 1.0
        
        return min(score, 10.0)
    
    def _create_json_format(
        self,
        enhanced_prompt: str,
        components: List[PromptComponent],
        techniques: List[EnhancementTechnique],
        analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Create the final JSON format output"""
        
        return {
            "enhanced_prompt": {
                "full_text": enhanced_prompt,
                "components": [
                    {
                        "type": comp.type,
                        "content": comp.content,
                        "importance": comp.importance
                    } for comp in components
                ],
                "structure": {
                    "has_sections": "\n" in enhanced_prompt,
                    "has_labels": ":" in enhanced_prompt,
                    "line_count": enhanced_prompt.count("\n") + 1,
                    "word_count": len(enhanced_prompt.split()),
                    "character_count": len(enhanced_prompt)
                }
            },
            "enhancements": {
                "techniques_used": [
                    {
                        "name": tech.name,
                        "description": tech.description
                    } for tech in techniques if tech.applied
                ],
                "improvement_areas": [
                    "clarity",
                    "specificity", 
                    "structure",
                    "completeness",
                    "actionability"
                ]
            },
            "analysis": {
                "original_type": analysis.get("prompt_type", "general"),
                "complexity_level": analysis.get("complexity", "unknown"),
                "clarity_score": analysis.get("clarity_score", 0),
                "specificity_level": analysis.get("specificity", "unknown"),
                "action_verbs_found": analysis.get("action_verbs", []),
                "completeness": analysis.get("completeness", "unknown")
            },
            "recommendations": {
                "usage_tips": [
                    "Use this enhanced prompt with your preferred AI model",
                    "Adjust the style and detail level based on your needs",
                    "Add specific examples if required for your use case",
                    "Consider the target audience when using this prompt"
                ],
                "best_for": self._get_best_use_cases(analysis.get("prompt_type", "general")),
                "suggested_improvements": self._get_suggested_improvements(analysis)
            }
        }
    
    def _get_best_use_cases(self, prompt_type: str) -> List[str]:
        """Get best use cases for the prompt type"""
        
        use_cases = {
            "coding": ["Code generation", "Debugging", "Algorithm design", "System architecture", "API development"],
            "writing": ["Content creation", "Storytelling", "Documentation", "Technical writing", "Creative projects"],
            "explanation": ["Teaching", "Documentation", "Knowledge sharing", "Training materials", "Educational content"],
            "analysis": ["Data analysis", "Research", "Decision making", "Market research", "Performance evaluation"],
            "creation": ["Design", "Innovation", "Brainstorming", "Product development", "Creative projects"],
            "calculation": ["Mathematical problems", "Financial calculations", "Statistical analysis", "Engineering calculations"],
            "general": ["Various AI tasks", "General assistance", "Problem solving", "Information gathering", "Task planning"]
        }
        
        return use_cases.get(prompt_type, use_cases["general"])
    
    def _get_suggested_improvements(self, analysis: Dict[str, Any]) -> List[str]:
        """Get suggested improvements based on analysis"""
        
        suggestions = []
        
        if analysis.get("clarity_score", 0) < 7:
            suggestions.append("Consider adding more specific details and clear objectives")
        
        if analysis.get("specificity", "low") == "low":
            suggestions.append("Add concrete examples and specific requirements")
        
        if analysis.get("word_count", 0) < 10:
            suggestions.append("Expand the prompt with more context and details")
        
        if not analysis.get("action_verbs", []):
            suggestions.append("Include clear action verbs to specify what you want")
        
        if not suggestions:
            suggestions.append("The prompt is well-structured and ready to use")
        
        return suggestions
    
    def _fallback_enhancement(
        self, 
        prompt: str, 
        context: Optional[str],
        style: PromptStyle
    ) -> PromptResponse:
        """Fallback enhancement when API fails"""
        
        enhanced = self._rule_based_enhancement(prompt, style)
        techniques = self._get_applied_techniques(enhanced)
        components = self._extract_components(enhanced)
        analysis = self._analyze_prompt(prompt)
        
        return PromptResponse(
            original_prompt=prompt,
            enhanced_prompt=enhanced,
            improvements=["Applied rule-based enhancements", "Structured the prompt better", "Added clarity and organization"],
            techniques_applied=techniques,
            components=components,
            metadata={
                "method": "rule-based",
                "original_length": len(prompt),
                "enhanced_length": len(enhanced)
            },
            score=7.5,
            json_format=self._create_json_format(enhanced, components, techniques, analysis)
        )
