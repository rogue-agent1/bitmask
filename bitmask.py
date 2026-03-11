#!/usr/bin/env python3
"""Bitmask — bit manipulation toolkit and permission system.

One file. Zero deps. Does one thing well.

Common bit tricks, bitfield struct, and Unix-style permission flags.
"""
import sys

class BitSet:
    """Dynamic bitset with arbitrary size."""
    def __init__(self, size=64):
        self._words = [0] * ((size + 63) // 64)
        self._size = size

    def set(self, i):
        self._words[i // 64] |= 1 << (i % 64)

    def clear(self, i):
        self._words[i // 64] &= ~(1 << (i % 64))

    def test(self, i):
        return bool(self._words[i // 64] & (1 << (i % 64)))

    def toggle(self, i):
        self._words[i // 64] ^= 1 << (i % 64)

    def count(self):
        return sum(bin(w).count('1') for w in self._words)

    def __and__(self, other):
        r = BitSet(max(self._size, other._size))
        for i in range(min(len(self._words), len(other._words))):
            r._words[i] = self._words[i] & other._words[i]
        return r

    def __or__(self, other):
        r = BitSet(max(self._size, other._size))
        for i in range(max(len(self._words), len(other._words))):
            a = self._words[i] if i < len(self._words) else 0
            b = other._words[i] if i < len(other._words) else 0
            r._words[i] = a | b
        return r

    def __repr__(self):
        bits = ''.join('1' if self.test(i) else '0' for i in range(min(self._size, 32)))
        return f"BitSet({bits}{'...' if self._size > 32 else ''})"

# Common bit tricks
def is_power_of_2(n): return n > 0 and (n & (n - 1)) == 0
def next_power_of_2(n):
    n -= 1; n |= n>>1; n |= n>>2; n |= n>>4; n |= n>>8; n |= n>>16; n |= n>>32
    return n + 1
def lowest_set_bit(n): return n & (-n)
def clear_lowest_bit(n): return n & (n - 1)
def count_bits(n): return bin(n).count('1')
def reverse_bits(n, width=32):
    r = 0
    for _ in range(width):
        r = (r << 1) | (n & 1)
        n >>= 1
    return r
def swap_bits(n, i, j):
    if ((n >> i) ^ (n >> j)) & 1:
        n ^= (1 << i) | (1 << j)
    return n

class Permissions:
    """Unix-style permission flags."""
    READ = 0x4
    WRITE = 0x2
    EXECUTE = 0x1

    def __init__(self, owner=0, group=0, other=0):
        self.flags = (owner << 6) | (group << 3) | other

    def can(self, who, perm):
        shift = {'owner': 6, 'group': 3, 'other': 0}[who]
        return bool(self.flags & (perm << shift))

    def grant(self, who, perm):
        shift = {'owner': 6, 'group': 3, 'other': 0}[who]
        self.flags |= perm << shift

    def revoke(self, who, perm):
        shift = {'owner': 6, 'group': 3, 'other': 0}[who]
        self.flags &= ~(perm << shift)

    def __repr__(self):
        s = ''
        for shift in (6, 3, 0):
            bits = (self.flags >> shift) & 7
            s += 'r' if bits & 4 else '-'
            s += 'w' if bits & 2 else '-'
            s += 'x' if bits & 1 else '-'
        return f"{s} ({oct(self.flags)})"

def main():
    print("=== Bit Tricks ===")
    for n in [0, 1, 2, 7, 8, 16, 255]:
        print(f"  {n:3d}: power_of_2={is_power_of_2(n)}, bits={count_bits(n)}, next_pow2={next_power_of_2(max(n,1))}")

    print(f"\n  reverse_bits(0b1010, 4) = {reverse_bits(0b1010, 4):04b}")
    print(f"  swap_bits(0b1010, 1, 3) = {swap_bits(0b1010, 1, 3):04b}")
    print(f"  lowest_set_bit(12) = {lowest_set_bit(12)}")

    print("\n=== BitSet ===")
    bs = BitSet(128)
    for i in [0, 5, 7, 42, 100]:
        bs.set(i)
    print(f"  {bs}, popcount={bs.count()}")

    print("\n=== Permissions ===")
    p = Permissions(owner=7, group=5, other=4)
    print(f"  {p}")
    print(f"  owner can write: {p.can('owner', Permissions.WRITE)}")
    print(f"  other can write: {p.can('other', Permissions.WRITE)}")
    p.grant('other', Permissions.WRITE)
    print(f"  after grant: {p}")

if __name__ == "__main__":
    main()
