import re 
def get_most_common_letter(text):
    counter = {}
    text = re.sub(r'[^a-zA-Z0-9\s]', "", text.strip().replace(" ", ""))
    
    for char in text:
        counter[char] = counter.get(char, 0) + 1
    print(counter)

    letter = sorted(counter.items(), key=lambda item: item[1], reverse= True) [0][0]
    
    return letter


print(f"""
Running:  get_most_common_letter("the roof, the roof, the roof is on fire!"))
Expected: o
Actual:   {get_most_common_letter("the roof, the roof, the roof is on fire!")}
""")
