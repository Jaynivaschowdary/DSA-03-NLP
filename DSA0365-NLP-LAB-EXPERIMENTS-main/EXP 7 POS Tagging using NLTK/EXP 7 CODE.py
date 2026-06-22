import nltk

nltk.download('averaged_perceptron_tagger_eng')
import nltk

sentence = "The cat is sleeping"

tokens = nltk.word_tokenize(sentence)

tags = nltk.pos_tag(tokens)

print(tags)
