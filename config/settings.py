from pathlib import Path

# Root Directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Input Files
DOCSPEC_PATH = PROJECT_ROOT / "sample_inputs" / "docspec" / "DocSpec - Copy.docx"

XML_PATH = PROJECT_ROOT / "sample_inputs" / "xml" / "input.xml"

PDF_PATH = PROJECT_ROOT / "sample_inputs" / "letters" / "The Letter.pdf"

# Output
OUTPUT_DIR = PROJECT_ROOT / "outputs"

# Logs
LOG_DIR = PROJECT_ROOT / "logs"
COMPILED_REPOSITORY = (
    OUTPUT_DIR /
    "compiled_repository.json"
)