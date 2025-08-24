from word_ladder import word_ladder_steps

def test():
    # Test 1: Basic example
    result1 = word_ladder_steps("hit", "cog", ["hot","dot","dog","lot","log","cog"])
    print(f"hit->cog: {result1} steps (should be 5)")
    
    # Test 2: Impossible
    result2 = word_ladder_steps("hit", "cog", ["hot","dot","dog","lot","log"])
    print(f"impossible: {result2} steps (should be 0)")
    
    # Test 3: Simple
    result3 = word_ladder_steps("a", "c", ["a","b","c"])
    print(f"a->c: {result3} steps (should be 2)")
    
    # Test 4: Same word
    result4 = word_ladder_steps("word", "word", ["word"])
    print(f"same word: {result4} steps (should be 1)")

if __name__ == "__main__":
    test()