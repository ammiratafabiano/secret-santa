FROM python:3.12-slim

# Set up the working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Create persistence directories
RUN mkdir -p /app/logs /app/data

# Run the bot
CMD ["python", "main.py"]
