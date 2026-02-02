# LangGraph Multi-Agent System (Offline with Ollama)

This project demonstrates a multi-agent system built using LangGraph.
It shows how multiple agents can collaborate using shared state and memory.
The system runs fully offline using Ollama (LLaMA 3).

## Features
- Multi-agent architecture using LangGraph
- Planner agent for task routing
- Researcher and Coder agents
- Shared state propagation
- Memory agent for conversation history
- Offline LLM inference with Ollama

## Project Structure
langgraph-multi-agent/
- agents/
- main.py
- requirements.txt
- README.md

## Setup Instructions

1. Clone the repository
git clone <your-github-repo-url>
cd langgraph-multi-agent

2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Install and start Ollama
brew install ollama
ollama start

5. Download model
ollama pull llama3

## Run the Application
python main.py

## Author
Yeshwant Chintakindi
