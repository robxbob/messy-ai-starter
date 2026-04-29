#!/bin/bash

# Start Ollama in the background
ollama serve &
OLLAMA_PID=$!

# Wait for the Ollama server to be ready
echo "Waiting for Ollama server to be ready..."
while ! (timeout 1 bash -c "</dev/tcp/localhost/11434") &> /dev/null; do
  sleep 1
done

# Pull the model specified in the environment variable
echo "Pulling model: $OLLAMA_MODEL"
ollama pull $OLLAMA_MODEL

# Keep alive as long as ollama is running
wait $OLLAMA_PID