# token: Randall-Graida-1234

def get_words():
    """Collects words from user input until '0' is entered."""
    words = []
    print("Enter words one by one. Type '0' to stop.")
    
    while True:
        user_input = input("Word: ").strip()
        
        if user_input == '0':
            break
            
        if not user_input:
            print("Input cannot be empty.")
            continue
            
        if not user_input.isalpha():
            print("Please enter a valid word (letters only).")
            continue
            
        words.append(user_input)
        
    return words

def analyze_words(words):
    """Calculates and prints statistics about the word list."""
    if not words:
        print("No words were entered.")
        return

    longest = words[0]
    shortest = words[0]
    total_length = 0
    vowel_start_count = 0
    vowels = "aeiouAEIOU"

    for word in words:
        # Check longest
        if len(word) > len(longest):
            longest = word
        
        # Check shortest
        if len(word) < len(shortest):
            shortest = word
            
        # Accumulate length
        total_length += len(word)
        
        # Check vowel start
        if word[0] in vowels:
            vowel_start_count += 1

    avg_length = total_length / len(words)

    print("\n--- Analysis Results ---")
    print(f"Total words: {len(words)}")
    print(f"Longest word: {longest} ({len(longest)} chars)")
    print(f"Shortest word: {shortest} ({len(shortest)} chars)")
    print(f"Average length: {avg_length:.2f}")
    print(f"Words starting with a vowel: {vowel_start_count}")

def main():
    """Main function to run the Word List Analyzer."""
    print("Welcome to the Word List Analyzer!")
    words = get_words()
    analyze_words(words)

if __name__ == "__main__":
    main()

# --- Test Cases ---
# Test Case 1:
# Input:
#   "Apple"
#   "banana"
#   "cat"
#   "0"
# Expected Output:
#   Longest: banana (6)
#   Shortest: cat (3)
#   Average: 4.67
#   Vowel starts: 1 (Apple)

# Test Case 2:
# Input:
#   "sky"
#   "fly"
#   "0"
# Expected Output:
#   Longest: sky (3)
#   Shortest: sky (3) (or fly)
#   Average: 3.00
#   Vowel starts: 0
