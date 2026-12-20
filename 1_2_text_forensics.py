# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper, "| Lowercase:", lower, "| Digits:", digits)
print("Special symbols:", special, "| Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", reversed_words)

# Mask email-like text and phone-like digit sequences in the preview.
masked = re.sub(r"([\w.-])[ \w.-]*(@[\w.-]+\.[A-Za-z]{2,})",
                lambda m: m.group(1) + "***" + m.group(2), paragraph)
masked = re.sub(r"\b\d{6,}\b", lambda m: "*" * (len(m.group()) - 2) + m.group()[-2:], masked)
print("Masked preview:", masked[:180])

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\n--- PASSWORD AUDIT ---")
labels = ["At least 10 characters", "Mixed uppercase and lowercase",
          "Contains a digit", "Contains a symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(rules)
print(f"Password strength: {score}/5")
