#!/usr/bin/env python3
"""
Regex Psychic - Because your regex patterns need therapy too.
Tells you why your regex is broken, with passive-aggressive accuracy.
"""

import re
import sys

def psychic_reading(pattern, test_string):
    """
    The psychic reveals why your regex is failing your expectations.
    Returns: A brutally honest diagnosis.
    """
    try:
        regex = re.compile(pattern)
    except re.error as e:
        return f"Your regex has a syntax error: {e}. Even regex101 would judge you."
    
    match = regex.search(test_string)
    
    if match:
        matched_text = match.group()
        start, end = match.span()
        return (
            f"Your regex matched: '{matched_text}' (positions {start}-{end})\n"
            f"Full match groups: {match.groups() or 'None'}\n"
            f"Diagnosis: It works! But are you sure this is what you wanted?"
        )
    else:
        # Psychic analysis: why didn't it match?
        insights = []
        
        # Check for common issues
        if "^" in pattern and not test_string.startswith(pattern.replace("^", "", 1).split("[")[0] if "[" in pattern else pattern.replace("^", "", 1)[0]):
            insights.append("Your ^ anchor expects start-of-string, but your string starts differently.")
        
        if "$" in pattern and not test_string.endswith(pattern.split("$")[0][-1]):
            insights.append("Your $ anchor expects end-of-string, but your string ends differently.")
        
        if "\\d" in pattern and not any(c.isdigit() for c in test_string):
            insights.append("You're looking for digits (\\d) but there are none. Numbers are hard.")
        
        if "\\w" in pattern and not any(c.isalnum() or c == "_" for c in test_string):
            insights.append("You want word characters (\\w) but found none. Maybe try emojis?")
        
        if "\\s" in pattern and not any(c.isspace() for c in test_string):
            insights.append("Looking for whitespace (\\s) in a string with none. Spaceless, like your soul.")
        
        if not insights:
            insights.append("The regex simply doesn't match. It's not you, it's the regex. (It's you.)")
        
        return f"No match found.\nPsychic insights:\n" + "\n".join(f"- {i}" for i in insights)

def main():
    """Main function - because every script needs one, apparently."""
    if len(sys.argv) != 3:
        print("Usage: python regex_psychic.py '<regex_pattern>' '<test_string>'")
        print("Example: python regex_psychic.py '\\d{3}-\\d{3}' '123-456'")
        sys.exit(1)
    
    pattern = sys.argv[1]
    test_string = sys.argv[2]
    
    print(f"\n🔮 Regex Psychic Session 🔮\n")
    print(f"Pattern: {pattern}")
    print(f"Test string: {test_string}")
    print("\n" + "="*50)
    print(psychic_reading(pattern, test_string))
    print("="*50)
    print("\nTherapy session complete. That'll be $150.")

if __name__ == "__main__":
    main()
