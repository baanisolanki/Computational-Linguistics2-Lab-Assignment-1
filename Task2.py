from collections import Counter
import pandas as pd

# Corpus
corpus = [
    "<s> peter piper picked a peck of pickled peppers </s>",
    "<s> a peck of pickled peppers peter piper picked </s>",
    "<s> if peter piper picked a peck of pickled peppers </s>",
    "<s> where s the peck of pickled peppers peter piper picked </s>"
]

# Tokenize the corpus
sentences = [sentence.split() for sentence in corpus]

# Find vocabulary
vocabulary = set()

for words in sentences:
    vocabulary.update(words)

V = len(vocabulary)

print("Vocabulary:", vocabulary)
print("Vocabulary size (V):", V)

# Count unigrams and bigrams
unigram_counts = Counter()
bigram_counts = Counter()

for words in sentences:

    # Count preceding words
    unigram_counts.update(words[:-1])

    # Count bigrams
    bigrams = zip(words[:-1], words[1:])
    bigram_counts.update(bigrams)

# Calculate Laplace-smoothed probabilities
rows = []

for (prev_word, word), count in bigram_counts.items():

    probability = (count + 1) / (unigram_counts[prev_word] + V)

    rows.append({
        "Previous Word": prev_word,
        "Current Word": word,
        "Bigram": f"{prev_word} {word}",
        "Bigram Count": count,
        "Previous Word Count": unigram_counts[prev_word],
        "Smoothed Count": count + 1,
        "Probability": probability
    })

# Create probability table
df = pd.DataFrame(rows)

# Sort table for readability
df = df.sort_values(
    by=["Previous Word", "Current Word"]
).reset_index(drop=True)

print("\nLaplace-Smoothed Bigram Probabilities:")
print(df.to_string(index=False))