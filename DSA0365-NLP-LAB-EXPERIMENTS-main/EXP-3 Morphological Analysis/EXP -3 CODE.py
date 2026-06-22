import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
from nltk.stem import PorterStemmer

ps = PorterStemmer()

word = "running"

print("Original Word:", word)
print("Root Word:", ps.stem(word))
