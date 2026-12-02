
from pdf_processor import extract_text_from_pdf

pdf_path = r"E:\REALTIME-RAG-QA\sample-documents\ai-interview-questions-intellipaat.pdf"
text = extract_text_from_pdf(pdf_path)

print("EXTRACTED PDF TEXT:")
print(text)
