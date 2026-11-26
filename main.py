text = input("Enter a sentence: ")

words = len(text.split())
characters = len(text)
sentences = text.count(".") + text.count("!") + text.count("?")

print("Words:", words)
print("Characters:", characters)
print("Sentences:", sentences)