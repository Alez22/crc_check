#!/usr/bin/env python3
"""
Statistical analysis of CRC32C collisions on 4-digit PINs.
This script calculates the CRC32C for all possible PINs (0000-9999)
and analyzes the collision probability.
"""

import crc32c
from collections import defaultdict


def pin_to_string(pin_number):
    """Convert a number to a 4-digit PIN string."""
    return f"{pin_number:04d}"


def calculate_crc32c_statistics():
    """
    Calculate CRC32C collision statistics for all 4-digit PINs.
    """
    print("CRC32C collision analysis for 4-digit PINs")
    print("=" * 60)
    print()

    # Dictionary: hash -> list of PINs that produce that hash
    hash_to_pins = defaultdict(list)

    # Total possible PINs (0000-9999)
    total_pins = 10000

    print(f"Calculating CRC32C for {total_pins} PINs...")

    # Calculate CRC32C for each PIN
    for pin_num in range(total_pins):
        pin_str = pin_to_string(pin_num)
        pin_bytes = pin_str.encode('utf-8')
        hash_value = crc32c.crc32c(pin_bytes)
        hash_to_pins[hash_value].append(pin_str)

    # Analyze results
    unique_hashes = len(hash_to_pins)
    collisions = 0
    collision_groups = []

    for hash_value, pins in hash_to_pins.items():
        if len(pins) > 1:
            collisions += len(pins) - 1  # Number of collisions for this hash
            collision_groups.append((hash_value, pins))

    # Print results
    print()
    print("RESULTS:")
    print("-" * 60)
    print(f"Total PINs analyzed:          {total_pins}")
    print(f"Unique hashes generated:      {unique_hashes}")
    print(f"Number of collisions:         {collisions}")
    print(f"Groups with collisions:       {len(collision_groups)}")
    print()

    # Calculate probability
    probability = collisions / total_pins * 100
    print(f"Collision probability:        {probability:.4f}%")
    print(f"Probability that two different PINs have the same hash: {collisions}/{total_pins}")
    print()

    # Show collision details if present
    if collision_groups:
        print("COLLISION DETAILS:")
        print("-" * 60)
        collision_groups.sort(key=lambda x: len(x[1]), reverse=True)

        for hash_value, pins in collision_groups:
            print(f"Hash 0x{hash_value:08X} ({hash_value}):")
            print(f"  PINs with this hash: {', '.join(pins)}")
            print(f"  Number of PINs: {len(pins)}")
            print()
    else:
        print("No collisions detected!")
        print("All 10,000 PINs have unique CRC32C hashes.")

    # Additional statistics
    print()
    print("ADDITIONAL STATISTICS:")
    print("-" * 60)
    print(f"CRC32C hash space:            2^32 = {2**32:,} possible values")
    print(f"Hash space utilization:       {unique_hashes / (2**32) * 100:.6f}%")
    print(f"Efficiency (no collisions):   {(total_pins - collisions) / total_pins * 100:.2f}%")


if __name__ == "__main__":
    try:
        calculate_crc32c_statistics()
    except ImportError:
        print("ERROR: The 'crc32c' module is not installed.")
        print("Install it with: pip install crc32c")
        exit(1)
