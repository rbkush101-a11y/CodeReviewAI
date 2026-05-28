# AI Code Reviewer

A small Python app that uses the OpenAI API to review input code and return:
- Errors
- Improvements
- Best practices

## Setup

1) Install deps
```bash
pip install -r requirements.txt
```

2) Set your API key (recommended via environment variable)

- Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your_key"
```

or create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_key
```

3) Run the Streamlit UI
```bash
streamlit run app.py
```

## Usage
Paste code into the text area and click **Review**.

## Notes
- The app never hardcodes API keys.
- You can choose a target language to improve the reviewer prompt.

