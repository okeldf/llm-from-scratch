from collections import Counter


class BytePairEncoding():

    def __init__(self, n_merges: int = 5) -> None:
        self.n_merges = n_merges
        self.merges_ = None


    def count_pairs_frequencies(self, sequences):
        major_hist = Counter()
        
        for sequence, factor in sequences:
            minor_hist = Counter(
                (sequence[i], sequence[i + 1])
                for i in range(len(sequence) - 1)
            )

            for k in minor_hist:
                minor_hist[k] *= factor

            major_hist.update(minor_hist)

        return major_hist


    def apply_merge(self, sequences, pair):
        new_sequences = []

        for j in range(len(sequences)):
            
            sequence = sequences[j]
            sentence = sequence[0]
            i = 0

            while i < len(sentence):
                if i < len(sentence) - 1 and (sentence[i], sentence[i + 1]) == pair:
                    sentence = sentence[:i] + [pair[0] + pair[1]] + sentence[i+2:]
                i += 1

            new_sequences.append((sentence, sequence[1]))
        
        return new_sequences


    def fit(self, sequences):
        self.merges_ = []

        for merge_i in range(self.n_merges):

            pairs_freq = self.count_pairs_frequencies(sequences)
            
            if pairs_freq == Counter():
                break
            
            most_common = pairs_freq.most_common(1)[0][0]
            self.merges_.append(most_common)

            sequences = self.apply_merge(sequences, most_common)


    def transform(self, sequences):

        new_sequences = []
        
        for j in range(len(sequences)):
            sequence = list(sequences[j])

            for merge in self.merges_:
                i = 0

                while i < len(sequence):
                    if i < len(sequence) - 1 and (sequence[i], sequence[i + 1]) == merge:
                        sequence = sequence[:i] + [merge[0] + merge[1]] + sequence[i+2:]
                    i += 1

            new_sequences.append(sequence)

        return new_sequences


if __name__ == '__main__':
    sequences = [
        (list("banana"), 2),
        (list("bandana"), 1)
    ]
    
    bpe = BytePairEncoding(n_merges=5)
    bpe.fit(sequences)

    tests = [
        "banana",
        "bandana",
        "bananada",
        "banal"
    ]

    transformed = bpe.transform(tests)

    print(transformed)
    # [['banana'], ['band', 'ana'], ['banana', 'd', 'a'], ['ban', 'a', 'l']]
