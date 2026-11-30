def reverse_words(sentence):
    words = []
    word = ""

    for char in sentence:
        if char != " ":
            word += char
        else:
            if word:
                words.append(word)
                word = ""

    if word:
        words.append(word)

    result = ""

    for i in range(len(words) - 1, -1, -1):
        result += words[i]

        if i != 0:
            result += " "

    return result


sentence = str(input("Enter a sentence: "))
print(reverse_words(sentence))