import random
import string
import re
from typing import List, Dict, Tuple

class AIPasswordGenerator:
    def __init__(self):
        # Common themes and their associated words/symbols
        self.themes = {
            'animals': ['Paw', 'Claw', 'Tail', 'Fur', 'Whisker', 'Bark', 'Meow', 'Roar'],
            'tech': ['Byte', 'Code', 'Hack', 'Data', 'Cloud', 'Net', 'App', 'Bot'],
            'nature': ['Leaf', 'Rock', 'Wave', 'Fire', 'Ice', 'Wind', 'Storm', 'Bloom'],
            'sports': ['Goal', 'Run', 'Jump', 'Kick', 'Throw', 'Catch', 'Score', 'Win'],
            'food': ['Spice', 'Sweet', 'Bite', 'Cook', 'Bake', 'Brew', 'Grill', 'Mix'],
            'space': ['Star', 'Moon', 'Sun', 'Galaxy', 'Comet', 'Orbit', 'Nova', 'Cosmic']
        }

        # Leet speak substitutions for added complexity
        self.leet_subs = {
            'a': ['@', '4'],
            'e': ['3'],
            'i': ['!', '1'],
            'o': ['0'],
            's': ['$', '5'],
            't': ['7'],
            'l': ['1', '|'],
            'b': ['8'],
            'g': ['9']
        }

    def analyze_input(self, password: str) -> Dict[str, any]:  # type: ignore
        """Analyze the input password to extract themes and patterns"""
        analysis = {
            'length': len(password),
            'themes': [],
            'has_numbers': bool(re.search(r'\d', password)),
            'has_special': bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password)),
            'has_upper': bool(re.search(r'[A-Z]', password)),
            'has_lower': bool(re.search(r'[a-z]', password)),
            'words': re.findall(r'[a-zA-Z]+', password),
            'numbers': re.findall(r'\d+', password)
        }

        # Detect themes based on words
        for word in analysis['words']:
            word_lower = word.lower()
            for theme, keywords in self.themes.items():
                if any(keyword.lower() in word_lower for keyword in keywords):
                    if theme not in analysis['themes']:
                        analysis['themes'].append(theme)

        return analysis

    def generate_suggestions(self, original_password: str, num_suggestions: int = 3) -> List[Dict[str, str]]:
        """Generate AI-powered password suggestions based on original input"""
        analysis = self.analyze_input(original_password)
        suggestions = []

        for _ in range(num_suggestions):
            suggestion = self._create_suggestion(analysis)
            strength = self._calculate_strength(suggestion)

            suggestions.append({
                'password': suggestion,
                'strength': strength,
                'explanation': self._generate_explanation(suggestion, analysis)
            })

        return suggestions

    def _create_suggestion(self, analysis: Dict) -> str:
        """Create a single password suggestion based on analysis"""
        # Start with base structure
        base_length = max(12, analysis['length'] + 4)  # Ensure minimum length

        # Extract meaningful parts from original
        base_words = analysis['words'][:2]  # Take first 2 words
        base_numbers = analysis['numbers'][:1]  # Take first number sequence

        # Build the password
        parts = []

        # Add transformed words
        for word in base_words:
            parts.append(self._transform_word(word))

        # Add numbers if present
        if base_numbers:
            parts.append(base_numbers[0])

        # Add random elements to reach desired length
        while len(''.join(parts)) < base_length:
            if random.choice([True, False]):
                # Add a themed element
                theme = random.choice(list(self.themes.keys()))
                keyword = random.choice(self.themes[theme])
                parts.append(self._transform_word(keyword))
            else:
                # Add random characters
                parts.append(self._generate_random_chars(2))

        # Join and apply leet speak
        password = ''.join(parts)
        password = self._apply_leet_speak(password)

        # Ensure it meets security criteria
        password = self._ensure_security_requirements(password)

        return password[:20]  # Limit length

    def _transform_word(self, word: str) -> str:
        """Transform a word to make it more secure"""
        if len(word) < 3:
            return word.upper()

        # Capitalize first letter
        transformed = word[0].upper() + word[1:].lower()

        # Add special characters
        if random.choice([True, False]):
            transformed += random.choice('!@#$%&*')

        return transformed

    def _generate_random_chars(self, length: int) -> str:
        """Generate random characters for password"""
        chars = string.ascii_letters + string.digits + '!@#$%^&*'
        return ''.join(random.choice(chars) for _ in range(length))

    def _apply_leet_speak(self, password: str) -> str:
        """Apply leet speak substitutions to some characters"""
        result = list(password)
        for i, char in enumerate(result):
            if char.lower() in self.leet_subs and random.random() < 0.3:  # 30% chance
                result[i] = random.choice(self.leet_subs[char.lower()])
        return ''.join(result)

    def _ensure_security_requirements(self, password: str) -> str:
        """Ensure the password meets basic security requirements"""
        # Ensure minimum length
        while len(password) < 12:
            password += self._generate_random_chars(1)

        # Ensure has uppercase
        if not re.search(r'[A-Z]', password):
            password = password[:-1] + random.choice(string.ascii_uppercase)

        # Ensure has lowercase
        if not re.search(r'[a-z]', password):
            password = password[:-1] + random.choice(string.ascii_lowercase)

        # Ensure has digit
        if not re.search(r'\d', password):
            password = password[:-1] + random.choice(string.digits)

        # Ensure has special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            password = password[:-1] + random.choice('!@#$%^&*')

        return password

    def _calculate_strength(self, password: str) -> str:
        """Calculate password strength (simplified version)"""
        length = len(password) >= 12
        upper = bool(re.search(r'[A-Z]', password))
        lower = bool(re.search(r'[a-z]', password))
        digit = bool(re.search(r'\d', password))
        special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

        score = sum([length, upper, lower, digit, special])
        if score == 5:
            return "Strong"
        elif score >= 3:
            return "Medium"
        else:
            return "Weak"

    def _generate_explanation(self, suggestion: str, analysis: Dict) -> str:
        """Generate explanation for why this suggestion is better"""
        explanations = []

        if len(suggestion) > analysis['length']:
            explanations.append(f"Increased length from {analysis['length']} to {len(suggestion)} characters")

        if not analysis['has_upper']:
            explanations.append("Added uppercase letters for complexity")
        if not analysis['has_numbers']:
            explanations.append("Incorporated numbers for additional security")
        if not analysis['has_special']:
            explanations.append("Added special characters to increase strength")

        if analysis['themes']:
            explanations.append(f"Maintained your {', '.join(analysis['themes'])} theme while making it secure")

        if not explanations:
            explanations.append("Enhanced overall security while preserving your original intent")

        return "; ".join(explanations)

# Global instance
_ai_generator = AIPasswordGenerator()

def generate_ai_suggestions(password: str, num_suggestions: int = 3) -> List[Dict[str, str]]:
    """Generate AI password suggestions using the global instance"""
    return _ai_generator.generate_suggestions(password, num_suggestions)
ai_generator = AIPasswordGenerator()

def generate_ai_suggestions(original_password: str, num_suggestions: int = 3) -> List[Dict[str, str]]:
    """Main function to generate AI suggestions"""
    return ai_generator.generate_suggestions(original_password, num_suggestions)
