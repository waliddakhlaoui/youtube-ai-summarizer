from text_processor import split_into_chunks

sample_text = " ".join(
    [f"word{i}" for i in range(1, 1201)]
)

chunks = split_into_chunks(
    sample_text,
    max_words=500,
    overlap=50
)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}: {len(chunk.split())} words")