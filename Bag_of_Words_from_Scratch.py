class BagOfWords:
    def __init__(self):
        self.vocabulary = []

    def convert_sentence_vector(self, sentence1, sentence2):
        s1 = sentence1.lower().split()
        s2 = sentence2.lower().split()

        self.vocabulary = []

        for word in s1:
            if word not in self.vocabulary:
                self.vocabulary.append(word)

        for word in s2:
            if word not in self.vocabulary:
                self.vocabulary.append(word)

        vector1 = []
        vector2 = []

        for word in self.vocabulary:
            if word in s1:
                vector1.append(1)
            else:
                vector1.append(0)

            if word in s2:
                vector2.append(1)
            else:
                vector2.append(0)

        return vector1, vector2

    def convert_vector_sentence(self, vector):
        result = []

        for i in range(len(vector)):
            if vector[i] == 1:
                result.append(self.vocabulary[i])

        return " ".join(result)


sentence1 = "I LOVE Programming Language"
sentence2 = "I LOVE Python"

obj = BagOfWords()

v1, v2 = obj.convert_sentence_vector(sentence1, sentence2)
print(v1)
print(v2)

print(obj.convert_vector_sentence([1, 1, 0, 0, 1]))
print(obj.convert_vector_sentence([1, 1, 1, 1, 0]))