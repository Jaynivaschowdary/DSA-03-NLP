import re

words = ["running","quickly","book"]

for word in words:
    if re.search("ing$", word):
        print(word,"-> VBG")
    elif re.search("ly$", word):
        print(word,"-> RB")
    else:
        print(word,"-> NN")
