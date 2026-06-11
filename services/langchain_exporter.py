from langchain_core.documents import Document


def to_langchain_document(
    master_json
):

    return Document(
        page_content=master_json["text"],
        metadata={
            "document_type":
                master_json["document_type"],

            "pages":
                master_json["pages"]
        }
    )