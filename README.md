# AI Chat CLI

A minimal terminal chatbot that talks to the OpenAI API. Type a message, get a reply, keep the conversation going — all from your terminal.

## What it does

- Sends your messages to OpenAI's `gpt-4o-mini` model
- Keeps the full conversation in memory so the assistant has context
- Handles errors cleanly (bad API key, no internet, API outages)
- Prints replies in a readable, formatted layout

## Requirements

- Python 3.11+
- An OpenAI API key — get one at https://platform.openai.com/api-keys

## Setup

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd ai-cli

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your API key
cp .env.example .env
# then open .env and replace the placeholder with your real key
```

## Running

```bash
python chat.py
```

Type `exit`, `quit`, or press `Ctrl-C` to stop.

## File structure

```
ai-cli/
├── chat.py           # The entire app (one file)
├── requirements.txt  # Python dependencies
├── .env.example      # Template for your API key
├── .env              # Your actual key (git-ignored)
└── README.md
```
