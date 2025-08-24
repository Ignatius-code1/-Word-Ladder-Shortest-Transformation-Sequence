def word_ladder_steps(start, end, words):
    # If we can't reach the end word, give up
    if end not in words:
        return 0
    
    # Words we haven't used yet
    unused = set(words)
    
    # Words to try next: [word, how_many_steps]
    to_try = [[start, 1]]
    
    # Keep trying until we run out of words
    while to_try:
        word, steps = to_try.pop(0)
        
        # Did we find it?
        if word == end:
            return steps
        
        # Try changing each letter
        for i in range(len(word)):
            for new_letter in 'abcdefghijklmnopqrstuvwxyz':
                # Make new word with one letter changed
                new_word = word[:i] + new_letter + word[i+1:]
                
                # Is this new word allowed and not used?
                if new_word in unused:
                    unused.remove(new_word)
                    to_try.append([new_word, steps + 1])
    
    return 0

# Try it
start = "hit"
end = "cog"
words = ["hot", "dot", "dog", "lot", "log", "cog"]

steps = word_ladder_steps(start, end, words)
print(f"Steps needed: {steps}")