def calculate(numbers, index=0):
    if index == len(numbers):
        return 0
    if numbers[index] < 0:
        return numbers[index] ** 4 + calculate(numbers, index + 1)
    return calculate(numbers, index + 1)
def process(data, index=0, results=None):
    if results is None:
        results = []
    if index >= len(data):
        return results
    x = int(data[index])
    numbers = list(map(int, data[index + 1].split()))
    if len(numbers) != x:
        results.append("-1")
    else:
        results.append(str(calculate(numbers)))
    return process(data, index + 2, results)
def main():
    import sys
    data = sys.stdin.read().splitlines()
    n = int(data[0])
    results = process(data[1:])
    sys.stdout.write("\n".join(results))
if __name__ == "__main__":
    main()