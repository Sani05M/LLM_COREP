import json
from datetime import datetime
from pathlib import Path
from .config import PROJECT_ROOT

class AuditLog:
    def __init__(self):
        self.log_dir = PROJECT_ROOT / "logs"
        if not self.log_dir.exists():
            self.log_dir.mkdir(parents=True)
        
        self.log_file = self.log_dir / f"audit_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jsonl"

    def log(self, query: str, response: dict):
        """Logs the query and full response for audit purposes."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "response": response
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
