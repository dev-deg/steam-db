## Setup

1. Create and activate virtual environment:
```bash
python -m venv .venv # On Windows
python3 -m venv .venv # On macOS/Linux
.\.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file with your database credentials:

Then edit `.env` and add your MongoDb connection string:
```
DATABASE_URI=
STEAM_DIRECTORY=
```

## Running the Application

1. Start the code once:
```bash
python app.py
```