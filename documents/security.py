from .models import Document
from .utils import generate_hash

def verify_document_integrity(doc_id):

    doc = Document.objects.get(document_id=doc_id)

    # recompute hash
    base_string = f"{doc.title}{doc.organization_id}{doc.created_at}"
    recalculated_hash = generate_hash(base_string)

    if doc.content_hash != recalculated_hash:
        return False, "Document Tampered"

    # check chain integrity
    prev_doc = Document.objects.filter(
        organization=doc.organization,
        chain_index=doc.chain_index - 1
    ).first()

    if doc.chain_index > 0 and prev_doc:
        if doc.previous_hash != prev_doc.content_hash:
            return False, "Chain Broken"

    return True, "Valid Document"