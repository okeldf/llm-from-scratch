# 2. Tokenizador por caracteres

text = 'gato banana'

id2token = sorted(set(list(text)))
token2id = {tok: ind for ind, tok in enumerate(id2token)}

codificado = [token2id[c] for c in text]

def encode(string: str):
    return [token2id[c] if c in token2id else -1 for c in string]

def decode(tokens: list):
    return ''.join([id2token[t] if t != -1 else '<UNK>' for t in tokens])

assert len(id2token) == len(set(id2token))
assert len(token2id) == len(id2token)

for token, token_id in token2id.items():
    assert id2token[token_id] == token

assert text == decode(encode(text))
assert '' == decode(encode(''))
assert 'aaa' == decode(encode('aaa'))
assert 'pato' != decode(encode('pato'))
assert '<UNK>ato' == decode(encode('pato'))


# 3. Tokenizador por palavras

text = 'o gato dormiu. O gato acordou.'

id2token = sorted(set(text.split()))
token2id = {tok: ind for ind, tok in enumerate(id2token)}

def encode(string: str):
    return [token2id[w] if w in token2id else -1 for w in string.split()]

def decode(tokens: list):
    return ' '.join([id2token[t] if t != -1 else '<UNK>' for t in tokens])

assert len(id2token) == len(set(id2token))
assert len(token2id) == len(id2token)

for token, token_id in token2id.items():
    assert id2token[token_id] == token

assert text == decode(encode(text))
assert '' == decode(encode(''))
assert 'gato gato gato' == decode(encode('gato gato gato'))
assert decode(encode('o')) != decode(encode('O'))
assert 'o gato levantou' != decode(encode('o gato levantou'))
assert 'o gato <UNK>' == decode(encode('o gato levantou'))


# Extra: Tokenização de múltiplas frases, baseado em palavras

texts = ['o gato dormiu.', 'o gato acordou.', 'a gata dormiu.']
text = texts[-1]

words = [word for txt in texts for word in txt.split()]

id2token = sorted(set(words))
token2id = {tok: ind for ind, tok in enumerate(id2token)}

def encode(string: str):
    return [token2id[w] if w in token2id else -1 for w in string.split()]

def decode(tokens: list):
    return ' '.join([id2token[t] if t != -1 else '<UNK>' for t in tokens])

assert len(id2token) == len(set(id2token))
assert len(token2id) == len(id2token)

for token, token_id in token2id.items():
    assert id2token[token_id] == token

assert text == decode(encode(text)), decode(encode(text))
assert '' == decode(encode(''))
assert 'gato gato gato' == decode(encode('gato gato gato'))
assert decode(encode('o')) != decode(encode('O'))
assert 'o gato levantou' != decode(encode('o gato levantou'))
assert 'o gato <UNK>' == decode(encode('o gato levantou'))


# Frequência de caracteres

## Python built-in

text = "o gato acordou e ganhou um biscoito do garoto"

id2token = sorted(set(list(text)))
token2id = {tok: ind for ind, tok in enumerate(id2token)}

def encode(string: str):
    return [token2id[c] if c in token2id else -1 for c in string]

def decode(tokens: list):
    return ''.join([id2token[t] if t != -1 else '<UNK>' for t in tokens])

n_chars = len(id2token)

char_hist = {}
pairs_hist = {}

for i, c in enumerate(text):
    if c not in char_hist:
        char_hist[c] = 1
    else:
        char_hist[c] += 1

    pair = c + ('<END>' if (i+1 >= len(text)) else text[i+1])

    if pair not in pairs_hist:
        pairs_hist[pair] = 1
    else:
        pairs_hist[pair] += 1

print(f'{char_hist=}')
print()
print(f'{pairs_hist=}')

## Collections

from collections import Counter

char_hist_c = {}
pairs_hist_c = {}

char_hist_c = Counter(text)
pairs_hist_c = Counter(
    (text[i] + text[i+1])
    for i in range(len(text) - 1)
)
pairs_hist_c[(text[-1], '<END>')] = 1

print(f'{char_hist_c=}')
print()
print(f'{pairs_hist_c=}')
