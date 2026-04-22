# Overview
Basic test app to connect an ollama ai to have full control over a postgres db.

# Setup
1. `docker compose up --build`
2. `docker compose exec ollama ollama pull gemma4:e2b` 
3. Open http://localhost:8501
4. In the input type: "Create a pet table with 20 pets. Each pet has a name, age, and type (dog, cat, etc..)"