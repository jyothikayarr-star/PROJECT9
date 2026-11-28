sentence = input("Enter a sentence: ")

words = sentence.lower().split()

for word in words:
    count = words.count(word)

    if count > 1:
        print(word, "appears", count, "times")

        while word in words:
            words.remove(word)