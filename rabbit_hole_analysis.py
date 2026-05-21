
import re
import nltk

from nltk.corpus import stopwords

stop_words = stopwords.words('english')

with open("down_the_rabbit_hole.txt", "r", encoding="utf-8") as f:
    text = f.read()

said_count = text.count("said")

text = text.replace('“', '"').replace('”', '"')

quote_count = text.count('"')

text = text.lower()

text = re.sub(r"[^\w\s]", " ", text)

words = text.split()

filtered_words = [word for word in words if word not in stop_words]

total_words = len(filtered_words)

said_density = (said_count / total_words) * 1000

quote_density = (quote_count / total_words) * 1000

unique_words = len(set(filtered_words))

lexical_diversity = unique_words / total_words

counts = {}

for word in filtered_words:
    counts[word] = counts.get(word, 0) + 1
        
rare_words = [word for word, count in counts.items() if count == 1]

print(f"Lexical diversity: {lexical_diversity:.2f}")
print(f"Rare words: {len(rare_words):.2f}")
print(f"Said count: {said_count:.2f}")
print(f"Quote count: {quote_count:.2f}")
print(f"Said density: {said_density:.2f}")
print(f"Quote density: {quote_density:.2f}")
