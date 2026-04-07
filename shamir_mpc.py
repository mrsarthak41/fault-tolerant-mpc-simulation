"""
shamir_mpc.py
Implements Shamir's Secret Sharing over a prime finite field.
"""
import secrets
from typing import List, Tuple

# 127-bit Mersenne Prime for the finite field: 2^127 - 1
PRIME = 170141183460469231731687303715884105727 

class ShamirSecretSharing:
    """
    Handles the generation of polynomial shares and reconstruction of secrets
    using Lagrange interpolation over a finite field F_p.
    """
    def __init__(self, prime: int = PRIME):
        self.prime = prime

    def _eval_at(self, poly: List[int], x: int) -> int:
        """Evaluates a polynomial at x modulo the prime."""
        result = 0
        for coeff in reversed(poly):
            result = (result * x + coeff) % self.prime
        return result

    def _extended_gcd(self, a: int, b: int) -> Tuple[int, int, int]:
        """Extended Euclidean Algorithm."""
        x, y, u, v = 0, 1, 1, 0
        while a != 0:
            q, r = b // a, b % a
            m, n = x - u * q, y - v * q
            b, a, x, y, u, v = a, r, u, v, m, n
        return b, x, y

    def _mod_inverse(self, k: int) -> int:
        """Finds the multiplicative inverse of k modulo the prime."""
        k = k % self.prime
        if k < 0:
            k += self.prime
        gcd, x, y = self._extended_gcd(k, self.prime)
        if gcd != 1:
            raise ValueError(f"Modular inverse does not exist for {k}")
        return x % self.prime

    def generate_shares(self, secret: int, n: int, t: int) -> List[Tuple[int, int]]:
        """
        Generates n shares with a threshold of t.
        The polynomial is f(x) = secret + a_1*x + ... + a_{t-1}*x^{t-1} mod P
        """
        if t > n:
            raise ValueError("Threshold t cannot be greater than number of shares n.")
        if secret >= self.prime:
            raise ValueError("Secret must be less than the prime.")

        # Generate random coefficients for the polynomial
        poly = [secret] + [secrets.randbelow(self.prime - 1) + 1 for _ in range(t - 1)]
        
        shares = []
        for i in range(1, n + 1):
            shares.append((i, self._eval_at(poly, i)))
        return shares

    def reconstruct_secret(self, shares: List[Tuple[int, int]]) -> int:
        """
        Reconstructs the secret using Lagrange interpolation at x = 0.
        """
        secret = 0
        for i, (x_i, y_i) in enumerate(shares):
            numerator = 1
            denominator = 1
            for j, (x_j, y_j) in enumerate(shares):
                if i != j:
                    numerator = (numerator * (-x_j)) % self.prime
                    denominator = (denominator * (x_i - x_j)) % self.prime
            
            lagrange_basis = (numerator * self._mod_inverse(denominator)) % self.prime
            secret = (secret + y_i * lagrange_basis) % self.prime
            
        return (secret + self.prime) % self.prime