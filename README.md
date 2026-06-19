# Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/social-agent.git
cd social-agent
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate again:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

Install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## 4. Install Ollama

Download and install Ollama:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

Pull the model used by the project:

```bash
ollama pull llama3.2
```

Test the model:

```bash
ollama run llama3.2
```

Exit with:

```text
/bye
```

---

## 5. Install FFmpeg

Download FFmpeg:

https://ffmpeg.org/download.html

Add FFmpeg to your system PATH.

Verify installation:

```bash
ffmpeg -version
```

---

## 6. Configure YouTube API Credentials

1. Create a Google Cloud Project.
2. Enable the YouTube Data API v3.
3. Create OAuth Client Credentials.
4. Download the OAuth credentials JSON file.
5. Rename it to:

```text
client_secret.json
```

6. Place it in the project root directory.

---

## 7. Verify Project Structure

```text
social-agent/
│
├── agents/
│   ├── content_agent.py
│   ├── media_agent.py
│   └── upload_agent.py
│
├── videos/
│   └── input.mp4
│
├── client_secret.json
├── requirements.txt
├── main.py
└── README.md
```

---

## 8. Run the Application

Update `main.py` with your video path and content notes:

```python
run_agent(
    "videos/input.mp4",
    "Motivational gym video about discipline and consistency"
)
```

Run:

```bash
python main.py
```

---

## Troubleshooting

### PowerShell Execution Policy Error

```text
running scripts is disabled on this system
```

Fix:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### Ollama Not Found

```text
'ollama' is not recognized as an internal or external command
```

Fix:
- Reinstall Ollama
- Restart PowerShell
- Verify Ollama is added to PATH

---

### YouTube Authentication Issues

Delete any existing token file and rerun the application to complete OAuth authentication again.

---

### AI Model Not Responding

Ensure Ollama is running and the model is installed:

```bash
ollama list
```

Expected output:

```text
NAME
llama3.2
```
