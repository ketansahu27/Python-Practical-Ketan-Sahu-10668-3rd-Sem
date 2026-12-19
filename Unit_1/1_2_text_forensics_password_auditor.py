"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 1
Question Number: 1.2
Title: Text Forensics & Password Policy Auditor
"""

import re
from collections import Counter

def audit_text(paragraph):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = {
        "Uppercase": sum(ch.isupper() for ch in paragraph),
        "Lowercase": sum(ch.islower() for ch in paragraph),
        "Digits": sum(ch.isdigit() for ch in paragraph),
        "Special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
        "Spaces": sum(ch.isspace() for ch in paragraph),
    }

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
    reversed_words = [w[::-1] for w in words]

    print("\n--- TEXT FORENSICS REPORT ---")
    print(f"Word count: {len(words)}")
    print(f"Sentence count: {len(sentences)}")
    for label, value in counts.items():
        print(f"{label}: {value}")
    print("Palindrome words:", palindrome_words or "None")
    print("Words reversed:", " ".join(reversed_words))

def mask_preview(text):
    # Mask email addresses and phone-like digit sequences.
    text = re.sub(r"([\w.-])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})",
                  r"\1***\2", text)
    text = re.sub(r"\b(\d{2})\d{5,}(\d{2})\b", r"\1*****\2", text)
    return text

def check_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password)
                                              and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    print("\n--- PASSWORD POLICY REPORT ---")
    for rule, passed in rules.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
    print(f"Strength score: {score}/5")
    print("Strength:", "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak")

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    if not paragraph:
        print("Paragraph cannot be empty.")
        return
    audit_text(paragraph)
    print("\nMasked preview:", mask_preview(paragraph))
    password = input("\nEnter a candidate password to audit: ")
    check_password(password)

if __name__ == "__main__":
    main()
