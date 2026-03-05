import fugashi
import re
from jamdict import Jamdict

filename = input("Enter your file name: ")
tagger = fugashi.Tagger()
jam = Jamdict(memory_mode = True)

with open(filename, "r", encoding = "utf-8") as text_file:
    text = text_file.read()

words_raw= set([word.surface for word in tagger(text)])
entries = []
clean_entries = []

for word in words_raw:
    entries.append(jam.lookup(word, lookup_ne = False).entries)

for i in range(len(entries)):
    if entries[i] != []:
        clean_entries.append(entries[i])

with open("result", "w", encoding= "utf-8") as file:
    for i in clean_entries:
        txt = str(i)
        file.write(re.sub("[\[\]]", "", txt.split(": ")[0]))
        file.write("\n")
        file.write(re.sub("[\[\]]", "", txt.split(": ")[1]))
        file.write("\n\n")
