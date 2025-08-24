# 🚀 Prompt Enhancer Bot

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
- **Deployment**: Docker, Heroku, Railway, Render

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Hugging Face API token
- Git

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd prompt-enhancer-bot
   ```

2. **Set up virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables**
   ```bash
   export HUGGINGFACE_TOKEN="your_token_here"
   export PORT=8000
   export HOST=0.0.0.0
   ```

5. **Run the application**
   ```bash
   python3 main.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:8000`

## 🐳 Docker Deployment

### Quick Docker Deploy

```bash
# Make deployment script executable
chmod +x deploy.sh

# Deploy with Docker
./deploy.sh docker
```

### Manual Docker Deploy

```bash
# Build the image
docker build -t prompt-enhancer-bot .

# Run the container
docker run -d \
  -p 8000:8000 \
  -e HUGGINGFACE_TOKEN=your_token_here \
  --name prompt-bot \
  prompt-enhancer-bot

# Or use Docker Compose
docker-compose up -d
```

## ☁️ Cloud Deployment

### 🚀 Heroku

1. **Install Heroku CLI**
   ```bash
   curl https://cli-assets.heroku.com/install.sh | sh
   ```

2. **Deploy using script**
   ```bash
   ./deploy.sh heroku
   ```

3. **Manual deployment**
   ```bash
   heroku create your-app-name
   heroku config:set HUGGINGFACE_TOKEN=your_token_here
   git push heroku main
   ```

### 🚂 Railway

1. **Install Railway CLI**
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy using script**
   ```bash
   ./deploy.sh railway
   ```

3. **Manual deployment**
   ```bash
   railway login
   railway init
   railway variables set HUGGINGFACE_TOKEN=your_token_here
   railway up
   ```

### 🎨 Render

1. **Deploy using script**
   ```bash
   ./deploy.sh render
   ```

2. **Manual deployment**
   - Go to [Render.com](https://render.com)
   - Create new Web Service
   - Connect your GitHub repository
   - Use these settings:
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python main.py`
     - **Environment Variables**: Set `HUGGINGFACE_TOKEN`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `HUGGINGFACE_TOKEN` | Your Hugging Face API token | Required |
| `PORT` | Server port | 8000 |
| `HOST` | Server host | 0.0.0.0 |

### API Endpoints

- `GET /` - Main application interface
- `POST /api/enhance` - Enhance a prompt
- `GET /api/health` - Health check
- `GET /api/examples` - Get example prompts

## 📊 API Usage

### Enhance a Prompt

```bash
curl -X POST "http://localhost:8000/api/enhance" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a story about a robot",
    "style": "creative",
    "target_model": "general"
  }'
```

### Response Format

```json
{
  "original_prompt": "Write a story about a robot",
  "enhanced_prompt": "Creative Challenge: Write a story about a robot...",
  "score": 8.5,
  "json_format": {
    "enhanced_prompt": { ... },
    "enhancements": { ... },
    "analysis": { ... },
    "recommendations": { ... }
  }
}
```

## 🎯 Enhancement Styles

- **Detailed**: Comprehensive, structured prompts
- **Concise**: Clear, to-the-point prompts
- **Creative**: Imaginative, inspiring prompts
- **Technical**: Precise, technical specifications
- **Academic**: Formal, scholarly prompts
- **Casual**: Friendly, conversational prompts

## 🔍 Health Monitoring

The application includes health checks for monitoring:

- **Health endpoint**: `/api/health`
- **Docker healthcheck**: Automatic container health monitoring
- **Load balancer ready**: Compatible with cloud load balancers

## 📁 Project Structure

```
prompt-enhancer-bot/
├── app/
│   ├── __init__.py
│   ├── models.py          # Pydantic models
│   └── prompt_enhancer.py # Core enhancement logic
├── static/
│   ├── styles.css         # Frontend styles
│   └── script.js          # Frontend logic
├── templates/
│   └── index.html         # Main UI template
├── main.py                # FastAPI application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── deploy.sh             # Deployment script
├── railway.json          # Railway configuration
├── render.yaml           # Render configuration
└── Procfile              # Heroku configuration
```

## 🚀 Performance & Scaling

- **Async processing**: Non-blocking API calls
- **Fallback system**: Rule-based enhancement when AI models fail
- **Health monitoring**: Built-in health checks
- **Container ready**: Optimized for container deployment
- **Load balancer compatible**: Ready for horizontal scaling

## 🔒 Security

- **Environment variables**: Secure token management
- **CORS configuration**: Configurable cross-origin settings
- **Input validation**: Pydantic model validation
- **Non-root user**: Docker security best practices

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Kill process on port 8000
   sudo fuser -k 8000/tcp
   # Or use different port
   PORT=8001 python3 main.py
   ```

2. **Missing dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Docker build issues**
   ```bash
   docker system prune -a
   docker build --no-cache -t prompt-enhancer-bot .
   ```

### Logs

- **Local**: Check terminal output
- **Docker**: `docker-compose logs -f`
- **Heroku**: `heroku logs --tail`
- **Railway**: `railway logs`
- **Render**: Check dashboard logs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Hugging Face for providing the AI models
- FastAPI for the excellent web framework
- The open-source community for inspiration

---

**Ready to enhance your prompts? Deploy now and start creating better AI interactions! 🚀✨**
