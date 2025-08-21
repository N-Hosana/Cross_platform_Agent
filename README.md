# Cross-Platform UI Agent

A Python agent that automates tasks across web UIs (Gmail, Outlook, etc.) using Selenium, with a simple LLM-like parser to map natural-language instructions to actions.

## Features

- Natural language to actions
- Provider adapters (Gmail, Outlook)
- Selenium-based browser automation with auto-provisioned drivers
- Cross-platform (Windows, macOS, Linux)

## Project Structure

```
cross_platform_ui_agent/
├─ agent/
│  ├─ __init__.py
│  ├─ generic_agent.py
│  ├─ providers/
│  │  ├─ __init__.py
│  │  ├─ gmail_adapter.py
│  │  └─ outlook_adapter.py
│  └─ llm_mock.py
├─ scripts/
│  └─ run_agent.py
├─ requirements.txt
├─ README.md
└─ .gitignore
```

## Prerequisites

- Python 3.8+
- Modern web browser (Chrome, Firefox, Edge)

## Installation

```bash
git clone <your-repo-url>
cd cross_platform_ui_agent
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
pip install -r requirements.txt
```

## Quick Start

```bash
py scripts/run_agent.py --interactive   
#or 
py scripts/run_agent.py --config config.json --interactive
# or
python scripts/run_agent.py "Check my Gmail inbox"

```

## Configuration

Preferred: environment variables via a `config.json` file in the project root.

"gmail_username": "your gmail account",
  "gmail_password": "generate an app password",
  "outlook_username": "outlook email",
  "outlook_password": "your password",


## Usage Examples

```python
from agent.generic_agent import GenericUIAgent

agent = GenericUIAgent()
agent.execute_task("Send an email to john@example.com with subject 'Meeting Tomorrow'")
```

## Troubleshooting

- WebDriver: Selenium (via Selenium Manager or webdriver-manager) will download drivers automatically.
- Ensure your browser is up to date.
- For Gmail with 2FA, use an App Password.
## Tasks
- login/test gmail
- send email
- login/test outlook
- check my Gmail inbox
- help
- quit


## License

MIT License. See `LICENSE`.
