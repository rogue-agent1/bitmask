#!/usr/bin/env python3
"""bitmask - Bitmask flag manager. Zero deps."""
import sys
def main():
    if len(sys.argv)<2:print('Usage: bitmask.py <value> [--flags name=bit,...]');sys.exit(1)
    val=int(sys.argv[1],0)
    flags={}
    if '--flags' in sys.argv:
        for f in sys.argv[sys.argv.index('--flags')+1].split(','):
            n,b=f.split('=');flags[n]=int(b)
    print(f'Value:  {val} (0x{val:x}, 0b{val:b})')
    if flags:
        print('Flags:')
        for n,b in sorted(flags.items(),key=lambda x:x[1]):
            on=bool(val&(1<<b));print(f'  bit {b:2d} {n:20s} {"ON" if on else "off"}')
if __name__=='__main__':main()
