#!/usr/bin/env python3
"""Test the index_range function."""

index_range = __import__(
    '0-simple_helper_function'
).index_range

print(index_range(1, 7))
print(index_range(3, 15))
