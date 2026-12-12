from collections import Counter

text = "python is fun and python is easy to learn"
counts = Counter(text.lower().split())

for word, count in counts.most_common(3):
    print(f"{word}: {count}")