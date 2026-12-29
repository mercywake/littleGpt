text = "hello gpt"
# chars dic
chars = sorted(set(text))
print(chars)

# chars -> int
stoi = {ch: i for i, ch in enumerate(chars)}

print("int", stoi)

# int -> chars
itos = {i: ch for ch, i in stoi.items()}
print('int', itos)

# encode
encode = lambda s: [stoi[ch] for ch in s]

print("encoded:",encode)

# decode
decode = lambda ids: "".join(itos[i] for i in ids)

print("decoded",decode)

#token
tokens = encode(text)

print("tokens:", tokens)
