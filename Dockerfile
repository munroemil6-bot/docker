# Docker reads this file to build a container image for the Quotes app.
# Each instruction creates a layer in the image.

# Step 1: Start from official Python 3.12 base image
# 'slim' variant is lightweight - only includes essentials
# This is the foundation operating system for our container
FROM python:3.12-slim

# Step 2: Set working directory inside container
# All subsequent commands and file copies use this as base directory
WORKDIR /app

# Step 3: Copy and install Python dependencies
# Copy requirements.txt first (separate from app code)
# This enables layer caching - dependencies only reinstall if requirements change
COPY requirements.txt .

# Install Python packages from requirements.txt
# --no-cache-dir reduces image size by not storing pip cache
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Copy application files
# Copy the Flask application code
COPY app.py .

# Copy HTML templates directory
COPY templates/ templates/

# Step 5: Expose port for external access
# Tell Docker the container listens on port 5000
# Actual port mapping happens at runtime with: docker run -p 5000:5000
EXPOSE 5000

# Step 6: Default command to run when container starts
# This command executes when the container launches
# CMD ["python", "app.py"] means: run the Flask application
CMD ["python", "app.py"]
