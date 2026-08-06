from collections import Counter
import pandas as pd

# Corpus from the given file
corpus = [
    "<s> peter piper picked a peck of pickled peppers </s>",
    "<s> a peck of pickled peppers peter piper picked </s>",
    "<s> if peter piper picked a peck of pickled peppers </s>",
    "<s> where s the peck of pickled peppers peter piper picked </s>"
]

# Count unigrams and bigrams
unigram_counts = Counter()
bigram_counts = Counter()

for sentence in corpus:
    words = sentence.split()

    # Count words that can act as the previous word
    unigram_counts.update(words[:-1])

    # Create and count bigrams
    bigrams = zip(words[:-1], words[1:])
    bigram_counts.update(bigrams)

# Calculate probabilities of observed bigrams
rows = []

for (prev_word, word), count in bigram_counts.items():

    probability = count / unigram_counts[prev_word]

    rows.append({
        "Previous Word": prev_word,
        "Current Word": word,
        "Bigram": f"{prev_word} {word}",
        "Bigram Count": count,
        "Previous Word Count": unigram_counts[prev_word],
        "Probability": probability
    })

# Create table
df = pd.DataFrame(rows)

# Sort for readability
df = df.sort_values(
    by=["Previous Word", "Current Word"]
).reset_index(drop=True)

print(df.to_string(index=False))