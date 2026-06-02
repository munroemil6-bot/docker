# Quotes Application - Docker + Flask

A fully-documented, containerized application for browsing, rating, and saving inspirational quotes. Perfect for learning Docker, Flask, and full-stack development!

## Features

- **Browse Quotes**: View quotes organized by category (Motivational, Success, Perseverance, Wisdom)
- **Rate Quotes**: Give 1-5 star ratings, app calculates averages
- **Favorites**: Save your favorite quotes for quick access
- **Random Quote**: Get inspired with a random quote
- **Fully Dockerized**: Containerized for consistent deployment
- **Fully Commented Code**: Every line explained for learning
- **GitHub Pages Docs**: Automatic documentation deployment

## Quick Start

### With Docker (Recommended)
```bash
# Build the Docker image
docker build -t quotes-app .

# Run the container
docker run -p 5000:5000 quotes-app

# Open in browser
# http://localhost:5000
```

### Without Docker
```bash
# Install dependencies
pip install -r requirements.txt

# Run Flask app
python app.py

# Open in browser
# http://localhost:5000
```

## Project Structure

```
quotes-app/
├── app.py                    # Flask backend with API endpoints
├── requirements.txt          # Python dependencies (Flask only)
├── Dockerfile               # Docker build configuration
├── templates/
│   └── index.html          # Interactive web interface
├── docs/
│   └── index.html          # GitHub Pages documentation
├── .github/workflows/
│   └── deploy.yml          # GitHub Actions automation
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## How It Works

### Backend (Flask)
The Flask application provides these API endpoints:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/quotes` | GET | Get all quotes |
| `/api/quotes/category/<name>` | GET | Get quotes by category |
| `/api/quotes/random` | GET | Get random quote |
| `/api/categories` | GET | Get available categories |
| `/api/quotes/<id>/rate` | POST | Rate a quote (1-5) |
| `/api/quotes/<id>/favorite` | POST | Toggle favorite |
| `/api/favorites` | GET | Get favorite quotes |
| `/api/info` | GET | Get app information |

### Frontend (HTML/CSS/JavaScript)
- Modern, responsive interface
- Fetch API calls to Flask backend
- Tab navigation (All Quotes, Favorites, Random)
- Category filtering dropdown
- Star rating display
- Favorite button with toggle

### Data
- **In-Memory Storage**: Currently stores quotes in Python dictionaries
- **5 Categories**: Motivational, Success, Perseverance, Wisdom, and more
- **15 Quotes**: Pre-loaded inspirational quotes from famous people

## API Examples

### Get All Quotes
```bash
curl http://localhost:5000/api/quotes
```

### Get Quotes by Category
```bash
curl http://localhost:5000/api/quotes/category/motivational
```

## Code Comments Explained

### `app.py` - Backend Logic
Every route includes comments explaining:
- What the endpoint does
- How Flask handles the request
- How data is processed
- What the response looks like
- Error handling

Example comment sections:
- Route decorators and their purpose
- JSON request/response handling
- Average rating calculation
- Favorite toggle logic

### `templates/index.html` - Frontend Interface
Comments explain:
- HTML semantic structure
- CSS Grid/Flexbox layouts
- Responsive design techniques
- Fetch API usage
- DOM manipulation
- JavaScript state management

### `Dockerfile` - Container Configuration
Comments explain each step:
- Base image selection (why `python:3.12-slim`)
- Working directory setup
- Dependency installation
- Code copying and optimization
- Port exposure
- Container startup command

## Understanding Docker Concepts

### Image vs Container
- **Image**: Blueprint containing app + dependencies (like a class)
- **Container**: Running instance of an image (like an object)

### Layers
- Each Dockerfile instruction creates a layer
- Unchanged layers are cached for faster rebuilds
- Dependencies are installed separately for efficiency

### Port Mapping
- Containers have isolated networking
- `-p 5000:5000` maps host port to container port
- Format: `-p <host>:<container>`

## GitHub Pages Deployment

### Setup
1. Push repository to GitHub
2. Go to **Settings** → **Pages**
3. Select **Deploy from a branch**
4. Choose **main** branch and **/docs** folder
5. Your docs will be available at `https://username.github.io/repo-name/`

### Automatic Deployment
- The GitHub Actions workflow in `.github/workflows/deploy.yml` runs on every push
- Automatically deploys `docs/` folder to GitHub Pages
- No manual steps needed!

## Docker Commands Reference

```bash
# Build image
docker build -t quotes-app .

# Run container (foreground)
docker run -p 5000:5000 quotes-app

# Run container (background)
docker run -d -p 5000:5000 quotes-app

# List running containers
docker ps

# List all containers
docker ps -a

# View container logs
docker logs <container-id>

# Stop container
docker stop <container-id>

# Remove container
docker rm <container-id>

# Remove image
docker rmi quotes-app

# Access container shell
docker exec -it <container-id> /bin/bash

# Clean up unused resources
docker system prune
```


## Troubleshooting

### Port Already in Use
```bash
docker run -p 8000:5000 quotes-app
# Visit http://localhost:8000
```

### Build Fails
```bash
docker build --no-cache -t quotes-app .
```

### View Logs
```bash
docker logs <container-id>
```

### Enter Container
```bash
docker exec -it <container-id> /bin/bash
```

