# Certificate Register Checker

## Step 1 Answers
1. **Certificates where code != hash of contents:** C0048, C0097, C0132
2. **Certificates where prev_code != row above:** C0073, C0120
3. **Student + course pairs with >1 certificate:** 35

## How to Run & Test
- **Step 1 CLI:** python checker.py
- **Unit tests:** python -m unittest -v
- **Step 2 Web UI:** python app.py (open http://127.0.0.1:5000)
