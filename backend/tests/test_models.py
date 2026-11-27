from app.models import Document , DocumentChunk

document = Document(
    title = "CrashLoopBackOff Guide",
    file_path="data/documentation/kubernetes/crashloopbackoff.md"
)

chunk = DocumentChunk(
    chunk_index=0,
    content="CrashLoopBackOff occurs when a container repeatedly fails."
)


document.chunks.append(chunk)

print("Document:", document.title)
print("Number of chunks:", len(document.chunks))
print("Chunk's parent document:", chunk.document.title)