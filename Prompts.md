1. Construct and show a table of probabilities for observed bigrams, including the start and
end symbols, given the above corpus. (2 points)

Prompt: The attached file contains a corpus. Write the python code to create a table of probabilities for observed bigrams. Use the formula for conditional probability in bigrams P{w_i |w_{i-1}) = {C(w_{i-1}, w_i)}/{C(w_{i-1})} to create a table of probabilities for observed bigrams for the text material provided in this corpus, (including the start symbols (<s>) and end symbol (</s>)).


2. Use Laplace smoothing to estimate the probability of unseen bigrams (2 points).

Prompt: Write the python code to get the table of probabilities for observed bigrams, after Laplace smoothing. Before Laplace smoothing, the formula for probability is P{w_i |w_{i-1}) = {C(w_{i-1}, w_i)}/{C(w_{i-1})}. In laplace smoothing we add 1 to every bigram count in the numerator and adjust the denominator by adding the total vocabulary size (V) to normalize the probabilities properly. The vocabulary refers to number of unique tokens. The formula hence becomes P{w_i |w_{i-1}) = {C(w_{i-1}, w_i) +1 }/{C(w_{i-1}) +V}

3. Construct and show a count-of-counts table for the bigrams. (2 points)

Prompts: Write the python code to create the count-of-counts table for the bigrams we have obtained. A count-of-counts table is a frequency-of-frequencies table which shows how many different items (here, bigrams) appeared a specific number of times. Therefore, to get the table, count the occurrences of every unique bigram ( r). Now, calculate count of counts,(N_r) i.e count of how many bigrams belong to each frequency bucket.

4. Adjust and show the bigram table using Good-Turing discounting. Use add-one smoothing
on the count-of-counts table if there are missing counts. (2 points)

Prompt: Write the python code to adjust and show the bigram table using Good-Turing discounting. Good-Turing smoothing adjusts the raw frequency( r) of a bigram to an adjusted count (r*) using the formula r* = (r + 1)*N_{r+1}}/{N_r}, where N_r represents the count-of-counts table. If there are missing counts in the count-of-counts table where N_{r+1} = 0, apply laplace smoothing to the count-of-counts table to handle those zeros before calculating the adjusted bigram table.

5. Give the probability of a missing bigram. (1 point)

Prompt: Write the python code to calculate and give the probability of a missing (unseen) bigram. In Good-Turing smoothing, the probability assigned to an unseen bigram is given by the formula P{unseen} = {N_1}/{N}, where N_1 is the number of bigrams that appeared exactly once and N is the total number of bigram tokens in the training corpus.

6. Briefly explain in your own words the purpose of smoothing the count-of-counts table. (1
point)
