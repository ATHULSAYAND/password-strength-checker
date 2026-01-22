#!/usr/bin/env python3

import re
import sys
from collections import Counter

class PasswordChecker:
    def __init__(self):
        self.common_passwords = [
            'password', '123456', '12345678', 'qwerty', 'abc123',
            'monkey', '1234567', 'letmein', 'trustno1', 'dragon',
            'baseball', '111111', 'iloveyou', 'master', 'sunshine',
            'ashley', 'bailey', 'passw0rd', 'shadow', '123123',
            'admin', 'root', 'toor', 'kali'
        ]
    
    def check_length(self, password):
        length = len(password)
        if length < 8:
            return 0, "Too short (minimum 8 characters)"
        elif length < 12:
            return 1, "Acceptable length"
        elif length < 16:
            return 2, "Good length"
        else:
            return 3, "Excellent length"
    
    def check_character_variety(self, password):
        score = 0
        feedback = []
        
        if re.search(r'[a-z]', password):
            score += 1
            feedback.append("✓ Lowercase letters")
        else:
            feedback.append("✗ Missing lowercase letters")
        
        if re.search(r'[A-Z]', password):
            score += 1
            feedback.append("✓ Uppercase letters")
        else:
            feedback.append("✗ Missing uppercase letters")
        
        if re.search(r'\d', password):
            score += 1
            feedback.append("✓ Numbers")
        else:
            feedback.append("✗ Missing numbers")
        
        if re.search(r'[!@#$%^&*(),.?":{}|<>_\-+=\[\]\\\/;~`]', password):
            score += 1
            feedback.append("✓ Special characters")
        else:
            feedback.append("✗ Missing special characters")
        
        return score, feedback
    
    def check_patterns(self, password):
        issues = []
        
        # Check for sequential characters
        if re.search(r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):
            issues.append("Contains sequential letters")
        
        # Check for sequential numbers
        if re.search(r'(012|123|234|345|456|567|678|789|890)', password):
            issues.append("Contains sequential numbers")
        
        # Check for repeated characters
        if re.search(r'(.)\1{2,}', password):
            issues.append("Contains repeated characters")
        
        # Check for keyboard patterns
        keyboard_patterns = ['qwerty', 'asdfgh', 'zxcvbn', '!@#$%^']
        for pattern in keyboard_patterns:
            if pattern in password.lower():
                issues.append(f"Contains keyboard pattern: {pattern}")
        
        return issues
    
    def check_common_password(self, password):
        if password.lower() in self.common_passwords:
            return True
        return False
    
    def calculate_entropy(self, password):
        # Calculate character pool size
        pool_size = 0
        if re.search(r'[a-z]', password):
            pool_size += 26
        if re.search(r'[A-Z]', password):
            pool_size += 26
        if re.search(r'\d', password):
            pool_size += 10
        if re.search(r'[^a-zA-Z0-9]', password):
            pool_size += 32
        
        # Entropy = log2(pool_size^length)
        import math
        if pool_size > 0:
            entropy = len(password) * math.log2(pool_size)
            return round(entropy, 2)
        return 0
    
    def check_password(self, password):
        if not password:
            return None
        
        total_score = 0
        
        print("\n" + "="*60)
        print("PASSWORD STRENGTH ANALYSIS")
        print("="*60)
        
        # Check if common password
        if self.check_common_password(password):
            print("\n⚠️  WARNING: This is a commonly used password!")
            print("Recommendation: Choose a unique password\n")
            return
        
        # Length check
        length_score, length_feedback = self.check_length(password)
        print(f"\n[LENGTH] {length_feedback}")
        print(f"  Length: {len(password)} characters")
        total_score += length_score
        
        # Character variety
        variety_score, variety_feedback = self.check_character_variety(password)
        print(f"\n[CHARACTER VARIETY]")
        for item in variety_feedback:
            print(f"  {item}")
        total_score += variety_score
        
        # Pattern check
        pattern_issues = self.check_patterns(password)
        print(f"\n[PATTERN ANALYSIS]")
        if pattern_issues:
            for issue in pattern_issues:
                print(f"  ⚠️  {issue}")
            total_score -= len(pattern_issues)
        else:
            print("  ✓ No obvious patterns detected")
        
        # Entropy
        entropy = self.calculate_entropy(password)
        print(f"\n[ENTROPY]")
        print(f"  Entropy: {entropy} bits")
        if entropy < 28:
            print("  Rating: Very Weak")
        elif entropy < 36:
            print("  Rating: Weak")
        elif entropy < 60:
            print("  Rating: Reasonable")
        elif entropy < 128:
            print("  Rating: Strong")
        else:
            print("  Rating: Very Strong")
        
        # Final score
        max_score = 10
        total_score = max(0, min(total_score, max_score))
        
        print(f"\n[OVERALL STRENGTH]")
        print(f"  Score: {total_score}/{max_score}")
        
        # Visual strength bar
        filled = int((total_score / max_score) * 20)
        bar = "█" * filled + "░" * (20 - filled)
        
        if total_score <= 3:
            strength = "WEAK"
            color = "\033[91m"  # Red
        elif total_score <= 6:
            strength = "MODERATE"
            color = "\033[93m"  # Yellow
        elif total_score <= 8:
            strength = "GOOD"
            color = "\033[92m"  # Green
        else:
            strength = "STRONG"
            color = "\033[92m"  # Green
        
        reset = "\033[0m"
        print(f"  {color}{bar}{reset} {strength}")
        
        # Recommendations
        print(f"\n[RECOMMENDATIONS]")
        if length_score < 2:
            print("  • Increase password length (aim for 12+ characters)")
        if variety_score < 4:
            print("  • Add missing character types (uppercase, lowercase, numbers, symbols)")
        if pattern_issues:
            print("  • Avoid predictable patterns and sequences")
        if total_score >= 8:
            print("  • Your password looks strong! Keep it safe.")
        
        print("="*60 + "\n")

def main():
    checker = PasswordChecker()
    
    print("""
╔═══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER - KALI LINUX            ║
║                    Security Assessment Tool                ║
╚═══════════════════════════════════════════════════════════╝
""")
    
    if len(sys.argv) > 1:
        # Password provided as argument
        password = sys.argv[1]
        checker.check_password(password)
    else:
        # Interactive mode
        print("Enter passwords to check (press Ctrl+C to exit)\n")
        try:
            while True:
                password = input("Password: ")
                if password:
                    checker.check_password(password)
                    print("\n" + "-"*60 + "\n")
        except KeyboardInterrupt:
            print("\n\nExiting... Stay secure!")
            sys.exit(0)

if __name__ == "__main__":
    main()
