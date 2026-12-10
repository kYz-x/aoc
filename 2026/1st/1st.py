from pathlib import Path

numbers = [int(line) for line in (Path(__file__).parent / "input.txt").read_text().split()]

def count_occurrences(nums):
    counts = {}
    for n in nums:
        counts[n] = (counts[n] if n in counts else 0) + 1
    return counts

counts = count_occurrences(numbers)
counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)
result, result2 = 1, 1

for key, n in counts[:3]:
    result *= key;

for key, n in counts[-3:]:
    result2 *= key;

print(counts[-3:])
print(f"Part 1: {result}")
print(f"Part 2: {result2}")