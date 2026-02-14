import tiktoken

encoder = tiktoken.encoding_for_model('gpt-4o')

# print(encoder.n_vocab)

text = "the cat sat on the mat"
tokens = encoder.encode(text)
print(tokens)

tokens = [3086, 9059, 10139, 402, 290, 2450]
decoded = encoder.decode(tokens)
print(decoded)