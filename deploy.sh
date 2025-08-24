#!/bin/bash

# Prompt Enhancer Bot Deployment Script
# Usage: ./deploy.sh [local|docker|heroku|railway|render]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required tools are installed
check_requirements() {
    print_status "Checking requirements..."
    
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed"
        exit 1
    fi
    
    if ! command -v pip &> /dev/null; then
        print_error "pip is not installed"
        exit 1
    fi
    
    print_success "Requirements check passed"
}

# Local deployment
deploy_local() {
    print_status "Deploying locally..."
    
    # Create logs directory
    mkdir -p logs
    
    # Install dependencies
    print_status "Installing dependencies..."
    pip install -r requirements.txt
    
    # Set environment variables
    export PORT=${PORT:-8000}
    export HOST=${HOST:-0.0.0.0}
    
    print_status "Starting server on port $PORT..."
    python3 main.py
}

# Docker deployment
deploy_docker() {
    print_status "Deploying with Docker..."
    
    # Check if Docker is installed
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    # Check if Docker Compose is installed
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    # Build and start containers
    print_status "Building Docker image..."
    docker-compose build
    
    print_status "Starting services..."
    docker-compose up -d
    
    print_success "Docker deployment completed!"
    print_status "Your bot is running at: http://localhost:8000"
    print_status "To view logs: docker-compose logs -f"
    print_status "To stop: docker-compose down"
}

# Heroku deployment
deploy_heroku() {
    print_status "Deploying to Heroku..."
    
    # Check if Heroku CLI is installed
    if ! command -v heroku &> /dev/null; then
        print_error "Heroku CLI is not installed. Please install it first:"
        print_status "curl https://cli-assets.heroku.com/install.sh | sh"
        exit 1
    fi
    
    # Check if logged in to Heroku
    if ! heroku auth:whoami &> /dev/null; then
        print_status "Please login to Heroku first:"
        heroku login
    fi
    
    # Create Heroku app if it doesn't exist
    APP_NAME=${HEROKU_APP_NAME:-"prompt-enhancer-bot-$(date +%s)"}
    print_status "Creating Heroku app: $APP_NAME"
    heroku create $APP_NAME
    
    # Set environment variables
    print_status "Setting environment variables..."
    heroku config:set HUGGINGFACE_TOKEN=$HUGGINGFACE_TOKEN
    
    # Deploy
    print_status "Deploying to Heroku..."
    git add .
    git commit -m "Deploy to Heroku" || true
    git push heroku main
    
    print_success "Heroku deployment completed!"
    print_status "Your bot is running at: https://$APP_NAME.herokuapp.com"
}

# Railway deployment
deploy_railway() {
    print_status "Deploying to Railway..."
    
    # Check if Railway CLI is installed
    if ! command -v railway &> /dev/null; then
        print_error "Railway CLI is not installed. Please install it first:"
        print_status "npm install -g @railway/cli"
        exit 1
    fi
    
    # Login to Railway
    print_status "Please login to Railway..."
    railway login
    
    # Initialize Railway project
    print_status "Initializing Railway project..."
    railway init
    
    # Set environment variables
    print_status "Setting environment variables..."
    railway variables set HUGGINGFACE_TOKEN=$HUGGINGFACE_TOKEN
    
    # Deploy
    print_status "Deploying to Railway..."
    railway up
    
    print_success "Railway deployment completed!"
    print_status "Your bot is running on Railway!"
}

# Render deployment
deploy_render() {
    print_status "Deploying to Render..."
    
    print_status "To deploy to Render:"
    print_status "1. Go to https://render.com"
    print_status "2. Create a new Web Service"
    print_status "3. Connect your GitHub repository"
    print_status "4. Use these settings:"
    echo "   - Build Command: pip install -r requirements.txt"
    echo "   - Start Command: python main.py"
    echo "   - Environment Variables:"
    echo "     HUGGINGFACE_TOKEN: $HUGGINGFACE_TOKEN"
    echo "     PORT: 8000"
    echo "     HOST: 0.0.0.0"
    
    print_success "Render deployment instructions provided!"
}

# Main deployment logic
main() {
    print_status "🚀 Prompt Enhancer Bot Deployment"
    print_status "=================================="
    
    # Check requirements
    check_requirements
    
    # Check if HUGGINGFACE_TOKEN is set
    if [ -z "$HUGGINGFACE_TOKEN" ]; then
        print_warning "HUGGINGFACE_TOKEN environment variable is not set"
        print_status "Please set it: export HUGGINGFACE_TOKEN=your_token_here"
        exit 1
    fi
    
    # Parse deployment type
    DEPLOY_TYPE=${1:-local}
    
    case $DEPLOY_TYPE in
        local)
            deploy_local
            ;;
        docker)
            deploy_docker
            ;;
        heroku)
            deploy_heroku
            ;;
        railway)
            deploy_railway
            ;;
        render)
            deploy_render
            ;;
        *)
            print_error "Unknown deployment type: $DEPLOY_TYPE"
            print_status "Available options: local, docker, heroku, railway, render"
            exit 1
            ;;
    esac
}

# Run main function
main "$@"

