# Temporal-Code-Execution-Flow-and-External-Polling


---

## Installation

1. **Create a Python virtual environment**:

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
```

2. **Instal dependencies**
```python 
pip install -r requirements.txt
```

3. **Start temporal server**
```bash
temporal server start-dev
```

4. **Start worker**
```bash
python worker.py
```

5. **Start External Polling - Simulate event generation handled by External Polling**
```bash
python polling_trigger.py
```
