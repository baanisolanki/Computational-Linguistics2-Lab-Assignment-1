from collections import Counter
import pandas as pd

# Corpus
corpus = [
    "<s> peter piper picked a peck of pickled peppers </s>",
    "<s> a peck of pickled peppers peter piper picked </s>",
    "<s> if peter piper picked a peck of pickled peppers </s>",
    "<s> where s the peck of pickled peppers peter piper picked </s>"
]

# Count all bigrams
bigram_counts = Counter()

for sentence in corpus:
    words = sentence.split()

    # Generate bigrams
    bigrams = zip(words[:-1], words[1:])

    # Count each bigram
    bigram_counts.update(bigrams)


# Count-of-counts
# bigram_counts.values() gives the frequency (r) of each unique bigram
count_of_counts = Counter(bigram_counts.values())


# Create the count-of-counts table
rows = []

for r, Nr in sorted(count_of_counts.items()):
    rows.append({
        "r": r,
        "N_r": Nr
    })

count_of_counts_df = pd.DataFrame(rows)

print("Count-of-Counts Table:")
print(count_of_counts_df.to_string(index=False))