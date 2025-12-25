from langchain_community.document_loaders import PyMuPDFLoader, PyPDFLoader
from langchain_community.document_loaders import TextLoader

# Load the text file
text_loader = TextLoader("notes.txt")

# Load the documents
docs = text_loader.load()

# Print the documents
print(docs)


# PDF loaded
pdf_loader = PyPDFLoader("hiL50690_ch02_020-043.pdf")
pdfDocs = pdf_loader.load()
print(pdfDocs)

# latest method for PDF loader
pdf = PyMuPDFLoader("hiL50690_ch02_020-043.pdf")
pdfDocs1 = pdf.load()
print(pdfDocs1)
