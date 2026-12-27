from text_processor import clean_text

sample_text = "Hello     everyone!\n\nWelcome to my video.   "

cleaned = clean_text(sample_text)

print("Before:", repr(sample_text))
print("After:", repr(cleaned))
