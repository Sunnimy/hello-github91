# hello-github91

## Running the example

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Expected output (dates will reflect the current month; sample shown from a December run):

```
📈 Demo: Weekly activity summary
• Records: 7 days
• Total count: 32
• Average per day: 4.57
• Peak day: 2025-12-04 (7)

Daily breakdown:
  - 2025-12-01 (Mon): 2
  - 2025-12-02 (Tue): 5
  - 2025-12-03 (Wed): 3
  - 2025-12-04 (Thu): 7
  - 2025-12-05 (Fri): 4
  - 2025-12-06 (Sat): 6
  - 2025-12-07 (Sun): 5
```

Tip: to leave the virtual environment, run `deactivate`.
