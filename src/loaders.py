import os
import warnings
import pdfplumber
import pandas as pd
from docx import Document
from pathlib import Path
from typing import List, Dict
import logging

# Suppress annoying warnings from openpyxl/others
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
warnings.filterwarnings("ignore", category=FutureWarning)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DocumentLoader:
    def __init__(self, directories: List[Path]):
        self.directories = directories
        self.documents = []

    def load_all(self) -> List[Dict]:
        """Loads all documents from specified directories."""
        for directory in self.directories:
            if not directory.exists():
                logger.warning(f"Directory not found: {directory}")
                continue
            
            for root, _, files in os.walk(directory):
                for file in files:
                    file_path = Path(root) / file
                    try:
                        content = self._load_file(file_path)
                        if content:
                            self.documents.append({
                                "source": str(file_path.relative_to(file_path.parents[len(file_path.parts) - directory.parent.parts.__len__() - 1])),
                                "filename": file,
                                "content": content
                            })
                    except Exception as e:
                        logger.error(f"Failed to load {file_path}: {e}")
        return self.documents

    def _load_file(self, file_path: Path) -> str:
        """Determines file type and loads content."""
        ext = file_path.suffix.lower()
        if ext == ".pdf":
            return self._load_pdf(file_path)
        elif ext in [".xlsx", ".xls"]:
            return self._load_excel(file_path)
        elif ext == ".docx":
            return self._load_docx(file_path)
        elif ext == ".csv":
            return self._load_csv(file_path)
        else:
            logger.info(f"Skipping unsupported file type: {file_path}")
            return ""

    def _load_pdf(self, file_path: Path) -> str:
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text

    def _load_excel(self, file_path: Path) -> str:
        # Load all sheets and convert to string
        excel_data = pd.read_excel(file_path, sheet_name=None)
        text = ""
        for sheet_name, df in excel_data.items():
            text += f"Sheet: {sheet_name}\n"
            text += df.to_string(index=False) + "\n"
        return text

    def _load_docx(self, file_path: Path) -> str:
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])

    def _load_csv(self, file_path: Path) -> str:
        df = pd.read_csv(file_path)
        return df.to_string(index=False)
