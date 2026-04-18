#!/bin/bash

echo "Starting AI DevOps Assistant..."

ollama serve &
sleep 5

python app/main.py $1
