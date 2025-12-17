# releaseNoteGenerator

A Python application for generating release notes.

## Setup

1. Create a virtual environment:
```bash
python3 -m venv venv
```

2. Activate the virtual environment:
```bash
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Environment Variables

The following environment variables can be set to configure the application:

- `JIRA_DOMAIN`: The JIRA domain 
- `TICKET_PREFIX`: The ticket prefix to match 

### Using a .env file (Recommended)

Create a `.env` file in the project root with your configuration:

```bash
JIRA_DOMAIN=JIRA_DOMAIN
TICKET_PREFIX=JIRA_BOARD_NAME
```

The application will automatically load these variables from the `.env` file when it starts.

### Using environment variables directly

You can also set them in your shell:

```bash
export JIRA_DOMAIN=JIRA_DOMAIN
export TICKET_PREFIX=JIRA_BOARD_NAME
python app.py
```

## Running the Application

```bash
python app.py
```