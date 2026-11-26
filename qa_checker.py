def evaluate_response(response, required_keywords, max_words):
    words = response.split()
    word_count = len(words)
    
    # Check 1: Word limit
    within_limit = word_count <= max_words
    
    # Check 2: Required keywords
    missing_keywords = []
    for kw in required_keywords:
        if kw.lower() not in response.lower():
            missing_keywords.append(kw)
            
    # Check 3: Overused AI filler words
    filler_words = ["delve", "tapestry", "testament", "moreover"]
    found_fillers = [w for w in filler_words if w in response.lower()]
    
    # Print report
    print(f"Word Count: {word_count}/{max_words} -> {'PASS' if within_limit else 'FAIL'}")
    print(f"Missing Keywords: {missing_keywords if missing_keywords else 'None (PASS)'}")
    print(f"Flagged Filler Words: {found_fillers if found_fillers else 'None (PASS)'}")

# Test the evaluator
ai_output = "Syntax governs how words combine into phrases. Moreover, it shapes sentence meaning."
keywords = ["syntax", "phrases", "meaning"]

evaluate_response(ai_output, keywords, max_words=20)
