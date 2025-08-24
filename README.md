
# 🚀 Prompt Enhancer Bot


> **Recommended Deployment: [Render](https://render.com)**
> This project is optimized for Render cloud deployment. See instructions below.

An intelligent AI-powered bot that enhances user prompts using Hugging Face models and returns them in structured JSON format. Features multiple enhancement styles, target models, and a modern dark-themed UI.

## ✨ Features

- **AI-Powered Enhancement**: Uses Hugging Face models for intelligent prompt improvement
- **Multiple Styles**: Detailed, Concise, Creative, Technical, Academic, and Casual
- **Target Model Support**: Optimized for different AI models
- **Structured Output**: Returns enhanced prompts in organized JSON format
- **Quality Scoring**: Provides enhancement quality scores
- **Modern UI**: Clean, responsive interface with dark theme
- **Fallback System**: Rule-based enhancement when AI models are unavailable

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **AI Models**: Hugging Face API (Mistral-7B, FLAN-T5, BART)
- **Frontend**: HTML5, CSS3, JavaScript
3. Set environment variables:
   - `HUGGINGFACE_TOKEN` (your Hugging Face API key)
   - `PORT` (optional, default is 8000)
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python main.py`
6. Click 'Create Web Service' to deploy

Your app will be live and your API key will remain secure!

---
### 🎨 Render

1. Go to [Render.com](https://render.com) and create a new Web Service
2. Connect your GitHub repository (`prompt-enhancer-bot`)
3. Set environment variables:
   - `HUGGINGFACE_TOKEN` (your Hugging Face API key)
   - `PORT` (optional, default is 8000)
4. Build Command: `pip install -r requirements.txt`

- **Docker healthcheck**: Automatic container health monitoring
- **Load balancer ready**: Compatible with cloud load balancers
