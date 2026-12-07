
sentences = [
  "Python is a programming language",
  "Python is an easy language",
  "Python is a portable language"
]

print("Given Sentence:")
for s in sentences:
  print(s)

word_set = []
for sentence in sentences:
  words = sentence.lower().split()
  word_set.append(words)

print("Words in each sentence:")
for i, ws in enumerate(word_set, start=1):
  print(f"sentence{i}:", ws)

common_words = set.intersection(*[set(ws) for ws in word_set])

print("Common words in all the sentences:", common_words)
