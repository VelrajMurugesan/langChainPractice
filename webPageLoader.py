from langchain_community.document_loaders import WebBaseLoader
loader = WebBaseLoader(
    "https://www.google.com/about/careers/applications/jobs/results?location =India")
docs = loader.load()
print(docs)
