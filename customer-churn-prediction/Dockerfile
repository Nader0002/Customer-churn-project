# Use a lightweight Python image

FROM python:3.13-slim


# Set the working directory inside the container

WORKDIR /app


# Copy the requirements file

COPY requirements.txt .


# Install Python dependencies

RUN pip install --no-cache-dir -r requirements.txt


# Copy the project files into the container

COPY . .


# Expose the FastAPI port

EXPOSE 8080


# Start the FastAPI app

CMD ["sh", "-c", "uvicorn api.main:app --host 0.0.0.0 --port ${PORT:-8080}"]