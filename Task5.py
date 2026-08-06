from collections import Counter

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
# 2. Create count-of-counts
# --------------------------------------------------

count_of_counts = Counter(bigram_counts.values())


# --------------------------------------------------
# 3. Find N1
#
# N1 = number of unique bigrams that occurred once
# --------------------------------------------------

N1 = count_of_counts.get(1, 0)


# --------------------------------------------------
# 4. Find N
#
# N = total number of bigram tokens in the corpus
# --------------------------------------------------

N = sum(bigram_counts.values())


# --------------------------------------------------
# 5. Calculate probability of unseen bigrams
#
# P(unseen) = N1 / N
# --------------------------------------------------

P_unseen = N1 / N


# --------------------------------------------------
# 6. Display results
# --------------------------------------------------

print("N1 =", N1)
print("Total number of bigram tokens (N) =", N)
print("Probability of unseen bigrams =", P_unseen)