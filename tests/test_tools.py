
from tools.document_search import search_documents

results = search_documents("payment")

for document in results:
    print("Title:", document["title"])
    print("Content:", document["content"])
    print("------------------------")
