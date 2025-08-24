
# 🚀 Prompt Enhancer Bot

[![Deploy on Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com)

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
