# AI File Organizer

## Overview
This project is a Python-based file organization tool that automatically sorts files into folders based on their extensions.

If the application encounters an unknown file extension, it queries the Gemini API to determine an appropriate category. The result is then stored locally in a JSON file so that future files with the same extension can be sorted without making additional API requests. The system is designed to reduce API usage through local caching


## Features
- Automatic file sorting by extension
- AI-based classification for unknown file types
- Local JSON caching to minimize API calls
- Secure API key management using `.env`
- Automatic folder creation
- Persistent category memory

## Technologies Used
- Python
- Google Gemini API
- JSON
- python-dotenv
- OS file system operations

## Installation

1. Clone the repository:
git clone https://github.com/lepisii/file-organizer.git
cd file-organizer

## Install the required packages: 
pip install -r requirements.txt

## Create a .env file in the project root and add your Gemini API key:
API_KEY=your_gemini_api_key_here

## Usage
1. python organizer.py

2. Enter the full path of the folder you want to sort when prompted
example: C:\Users\YourName\Downloads