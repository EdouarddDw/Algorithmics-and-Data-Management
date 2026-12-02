from collections import Counter
from collections import defaultdict

# exercies 1
def compare_txt(txt1, txt2):
    if not isinstance(txt1, str) and not isinstance(txt2, str):
        raise TypeError("file name is expected to be a string")
    with open(txt1, 'r', encoding='utf-8') as f1, open(txt2, 'r', encoding='utf-8') as f2:
        for line1, line2 in zip(f1, f2):
            if line1 != line2:
                return False
        return True

print(compare_txt('file1.txt', 'file2.txt'))
print(compare_txt('file1.txt', 'file3.txt'))

#exercise 2
words = ["Voltaire", "the", "great", "writer", "and", "poet", "was", "born", "in", "1694", "as", "François-Marie", "Arouet"]

def suffix_dic(s):
    suffix = []
    for words in s:
        last_two = words[-2:]
        suffix.append(last_two)
    counts = Counter(suffix)
    return counts

print(suffix_dic(words))

# exercise 3

def reverse_dic(d):
    reversed_dict = defaultdict(list)
    for k, v in d.items():
        reversed_dict[v].append(k)
    return reversed_dict

input = {"Mary": 25, "Karl": 35, "James": 20, "Stacy": 25, "Johanna": 37, "Ari": 35}

print(reverse_dic(input))
