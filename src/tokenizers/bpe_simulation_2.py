from collections import Counter

sequences = [
    list("aaaa"),
    list("ababa"),
    list("banana"),
]

pairs_hist = Counter(
    (sequence[i] + sequence[i + 1])
    for sequence in sequences
    for i in range(len(sequence) - 1)
)

print(f'{pairs_hist = }')

vocab = sorted(set([c for sequence in sequences for c in sequence]))
vocab.extend([x[0] for x in pairs_hist.most_common()])

print(f'{vocab = }')

new_sequences = []

for j in range(len(sequences)):
    sequence = sequences[j]
    print(sequence)

    for pair_freq in pairs_hist.most_common():
        pair = pair_freq[0]
        i = 0

        while i < len(sequence):
            if i < len(sequence) - 1 and sequence[i] + sequence[i + 1] == pair:
                sequence = sequence[:i]  + [sequence[i] + sequence[i + 1]] + sequence[i+2:]
                print(sequence)
            i += 1

    new_sequences.append(sequence)
    print()

print(new_sequences)

# OUTPUT:
# pairs_hist = Counter({'aa': 3, 'ba': 3, 'ab': 2, 'an': 2, 'na': 2})
# vocab = ['a', 'b', 'n', 'aa', 'ba', 'ab', 'an', 'na']
# ['a', 'a', 'a', 'a']
# ['aa', 'a', 'a']
# ['aa', 'aa']

# ['a', 'b', 'a', 'b', 'a']
# ['a', 'ba', 'b', 'a']
# ['a', 'ba', 'ba']

# ['b', 'a', 'n', 'a', 'n', 'a']
# ['ba', 'n', 'a', 'n', 'a']
# ['ba', 'n', 'an', 'a']

# [['aa', 'aa'], ['a', 'ba', 'ba'], ['ba', 'n', 'an', 'a']]