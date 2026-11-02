from collections import Counter

VOCAB_SIZE = 6

texts = [
    "gato gato gata",
    "gato gata",
]

pairs_hist = Counter(
    (text[i] + text[i + 1])
    for text in texts
    for i in range(len(text) - 1)
)

print(pairs_hist)
# Counter({'ga': 5, 'at': 5, 'to': 3, 'o ': 3, ' g': 3, 'ta': 2})

vocab = sorted(set([c for text in texts for c in text]))

print(f'{vocab = }')
# vocab = [' ', 'a', 'g', 'o', 't']

i = 0
while len(vocab) < VOCAB_SIZE and i < len(pairs_hist):
    vocab.append(pairs_hist.most_common()[i][0])
    i += 1

print(f'{vocab = }')
# # vocab = [' ', 'a', 'g', 'o', 't', 'ga']

new_texts = []

for j in range(len(texts)):
    text = texts[j]
    new_texts.append([])

    i = 0
    while i < len(text):
        if i < len(text) - 1 and text[i] + text[i + 1] in vocab:
            new_texts[j].append(text[i] + text[i + 1])
            i += 2
            continue

        new_texts[j].append(text[i])
        i += 1

print(new_texts)
# [['ga', 't', 'o', ' ', 'ga', 't', 'o', ' ', 'ga', 't', 'a'], ['ga', 't', 'o', ' ', 'ga', 't', 'a']]