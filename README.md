# H & f intelligence

A smart AI web app built with Flask and the OpenAI API.

## What it does

- Serves a web UI for sending prompts.
- Sends requests to OpenAI chat completion.
- Displays AI responses in the browser.

## Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate it:

- Windows PowerShell:
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- Windows Command Prompt:
  ```cmd
  .\.venv\Scripts\activate
  ```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set your OpenAI API key or a local model path:

- Windows PowerShell:
  ```powershell
  $env:OPENAI_API_KEY="your_api_key_here"
  $env:LOCAL_MODEL_PATH="C:\models\ggml-model-q4_0.bin"
  ```
- Windows Command Prompt:
  ```cmd
  set OPENAI_API_KEY=your_api_key_here
  set LOCAL_MODEL_PATH=C:\models\ggml-model-q4_0.bin
  ```

If `LOCAL_MODEL_PATH` is set, the app will use the local model first. If the local model is not configured, it falls back to OpenAI.

## Run the app

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Notes

- Replace `gpt-4o-mini` in `app.py` with another OpenAI model if needed.
- Set `LOCAL_MODEL_PATH` to a local model file to run inference locally.
- If both `LOCAL_MODEL_PATH` and `OPENAI_API_KEY` are set, the local model is used first.
