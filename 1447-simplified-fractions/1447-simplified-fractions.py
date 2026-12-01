class Solution:
    def simplifiedFractions(self, n: int) -> list[str]:
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        result = []
        for denominator in range(2, n + 1):
            for numerator in range(1, denominator):
                if gcd(numerator, denominator) == 1:
                    result.append(f"{numerator}/{denominator}")                    
        return result