import os
from typing import List, Dict, Any
from PyPDF2 import PdfReader

class PDFCourseMaterialParser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse(self) -> List[Dict[str, Any]]:
        """
        Parses the PDF file and extracts course material sections.
        Returns a list of dicts with keys: 'title', 'content', 'page', etc.
        """
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")
        reader = PdfReader(self.file_path)
        materials = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                materials.append({
                    'title': f'Page {i+1}',
                    'content': text,
                    'page': i+1
                })
        return materials

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python pdf_parser.py <pdf_file_path>")
        sys.exit(1)
    parser = PDFCourseMaterialParser(sys.argv[1])
    materials = parser.parse()
    for section in materials:
        print(f"--- {section['title']} ---\n{section['content'][:500]}\n")
