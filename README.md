# Hackiethon-2026-AI-RPG-demo

A demo AI RPG made by the HackMelbourne hackathon team.

## Setup (Beginners)

Use the setup script for your OS to create a virtual environment and install dependencies.

**Windows (PowerShell)**

```powershell
.\setup.ps1
```

**macOS / Linux**

```bash
chmod +x setup.sh
./setup.sh
```

Then run:

```powershell
.\.venv\Scripts\python interface.py
```

```bash
python interface.py
```


## How It Works (Beginner-Friendly)

This project has three main Python files, each with a clear job:

- `interface.py`: The Pygame user interface. It opens the game window, draws the story text and buttons, and listens for mouse clicks.
- `game_master.py`: The game logic. It keeps track of player stats, the choice history, and how many decisions have been made.
- `AI_model.py`: The AI bridge. It builds a prompt, calls the LLM through Groq's API, and safely parses the JSON response.

### The Flow of a Turn

1. The game starts in `interface.py` by calling `game_master.initial_state()`.
2. `game_master.py` asks the AI for the first story segment and 3 choices.
3. The UI shows the story and the three buttons.
4. When the player clicks a button, `interface.py` calls `game_master.advance(...)`.
5. The game master records the choice, updates stats, and asks the AI for the next part of the story.
6. This repeats until the max decision count is reached or the AI ends the story.

### Where Your API Key Lives

- The API key is stored in `.env.local` as `GROQ_API_KEY`.
- `AI_model.py` loads that file so it can call the model.

