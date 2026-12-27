from ai_service import summarize_transcript, combine_summaries

sample_chunks = [
    "Artificial intelligence allows computers to perform tasks that normally require human intelligence.",

    "Machine learning is a branch of AI. It allows systems to learn patterns from data.",

    "Deep learning uses neural networks. It is used in image recognition, language processing, and cybersecurity."
]

# Step 1: Summarize every chunk
summaries = summarize_transcript(sample_chunks)

# Step 2: Combine the individual summaries
final_summary = combine_summaries(summaries)

# Step 3: Display the final result
print("\nFINAL VIDEO SUMMARY:")
print(final_summary)