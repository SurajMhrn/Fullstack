import sys

def process_case(x, y_tokens):
    """
    Process a single test case.
    Returns the sum of Yn^4 for Yn <= 0, or -1 if the count of Yn is not equal to X.
    """
    if len(y_tokens) != x:
        return -1
    return sum(map(lambda y: y**4, filter(lambda y: y <= 0, map(int, y_tokens))))

def read_and_solve(n, acc=None):
    """
    Recursively read and solve N test cases from standard input.
    """
    if acc is None:
        acc = []
    if n <= 0:
        return acc
    x_line = sys.stdin.readline()
    if not x_line:
        return acc
    try:
        x = int(x_line.strip())
    except ValueError:
        return acc
    y_line = sys.stdin.readline()
    if not y_line:
        return acc
    y_tokens = y_line.split()
    acc.append(process_case(x, y_tokens))
    return read_and_solve(n - 1, acc)

def main():
    n_line = sys.stdin.readline()
    if not n_line:
        return
    try:
        n = int(n_line.strip())
    except ValueError:
        return
    results = read_and_solve(n)
    print("\n".join(map(str, results)))

if __name__ == "__main__":
    main()
