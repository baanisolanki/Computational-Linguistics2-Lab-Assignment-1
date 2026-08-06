from collections import Counter
import pandas as pd

# Corpus
corpus = [
    "<s> peter piper picked a peck of pickled peppers </s>",
    "<s> a peck of pickled peppers peter piper picked </s>",
    "<s> if peter piper picked a peck of pickled peppers </s>",
    "<s> where s the peck of pickled peppers peter piper picked </s>"
]

# --------------------------------------------------
# 1. Count all bigrams
# --------------------------------------------------

bigram_counts = Counter()

for sentence in corpus:
    words = sentence.split()
    bigrams = zip(words[:-1], words[1:])
    bigram_counts.update(bigrams)


# --------------------------------------------------
# 2. Create count-of-counts table
#    r   = frequency of a bigram
#    N_r = number of bigrams occurring r times
# --------------------------------------------------

count_of_counts = Counter(bigram_counts.values())

print("Original Count-of-Counts:")
for r in sorted(count_of_counts):
    print(f"r = {r}, N_r = {count_of_counts[r]}")


# --------------------------------------------------
# 3. Laplace smooth the count-of-counts
#
# If a frequency bucket is missing, its N_r is 0.
# Add 1 to every N_r so missing buckets become 1.
# --------------------------------------------------

max_r = max(bigram_counts.values())

smoothed_N = {}

# We need up to max_r + 1 because Good-Turing
# requires N_(r+1)
for r in range(1, max_r + 2):
    smoothed_N[r] = count_of_counts.get(r, 0) + 1


print("\nLaplace-Smoothed Count-of-Counts:")
for r in sorted(smoothed_N):
    print(f"r = {r}, Smoothed N_r = {smoothed_N[r]}")


# --------------------------------------------------
# 4. Calculate Good-Turing adjusted counts
#
# r* = (r + 1) * N_(r+1) / N_r
# --------------------------------------------------

rows = []

for (prev_word, word), r in bigram_counts.items():

    # If N_(r+1) exists normally, use original counts.
    # If it is missing, use Laplace-smoothed counts.
    if count_of_counts.get(r + 1, 0) != 0:
        Nr = count_of_counts[r]
        Nr_plus_1 = count_of_counts[r + 1]

    else:
        Nr = smoothed_N[r]
        Nr_plus_1 = smoothed_N[r + 1]

    # Good-Turing adjusted count
    r_star = (r + 1) * (Nr_plus_1 / Nr)

    rows.append({
        "Previous Word": prev_word,
        "Current Word": word,
        "Bigram": f"{prev_word} {word}",
        "Raw Count (r)": r,
        "N_r": Nr,
        "N_(r+1)": Nr_plus_1,
        "Adjusted Count (r*)": r_star
    })


# --------------------------------------------------
# 5. Create adjusted bigram table
# --------------------------------------------------

good_turing_df = pd.DataFrame(rows)

good_turing_df = good_turing_df.sort_values(
    by=["Raw Count (r)", "Previous Word", "Current Word"]
).reset_index(drop=True)

print("\nGood-Turing Adjusted Bigram Table:")
print(good_turing_df.to_string(index=False))