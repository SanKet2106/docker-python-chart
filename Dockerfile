# 1. Use an official Python image
FROM python:3.12-slim

# 2. Set the working directory
WORKDIR /app

# 3. Copy dependencies file
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application code
COPY app.py .

# 6. Document the application port
EXPOSE 5000

# 7. Start the Flask application
CMD ["python", "app.py"]
