words = ["The","dog","runs"]

tags = ["NN","NN","NN"]

if words[0].lower() == "the":
    tags[0] = "DT"

for i in range(len(words)):
    print(words[i],"->",tags[i])
