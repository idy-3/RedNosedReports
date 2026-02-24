def is_safe(report):
    """
    Part One logic:
    - Strictly increasing OR strictly decreasing
    - Adjacent differences between 1 and 3 inclusive
    """
    if len(report) < 2:
        return True

    diffs = [report[i+1] - report[i] for i in range(len(report) - 1)]

    # Check magnitude constraint
    if not all(1 <= abs(d) <= 3 for d in diffs):
        return False

    # Check strictly monotonic
    if all(d > 0 for d in diffs):
        return True
    if all(d < 0 for d in diffs):
        return True

    return False


def is_safe_with_dampener(report):
    """
    Part Two logic:
    - Safe normally
    - OR safe after removing one element
    """
    # Already safe
    if is_safe(report):
        return True

    # Try removing each element once
    for i in range(len(report)):
        modified = report[:i] + report[i+1:]
        if is_safe(modified):
            return True

    return False


def parse_report(line):
    return list(map(int, line.strip().split()))

def count_safe_reports(lines):
    """
    Takes a list of strings (each line is a report),
    returns the number of safe reports.
    """
    safe_count = 0
    
    for line in lines:
        report = parse_report(line)
        if is_safe(report):
            safe_count += 1

    return safe_count


def count_safe_reports_part_two(lines):
    safe_count = 0

    for line in lines:
        report = parse_report(line)
        if is_safe_with_dampener(report):
            safe_count += 1

    return safe_count


# Read input from input.txt
def read_input_file(filename="input.txt"):
    with open(filename, "r") as f:
        lines = f.readlines()
    return lines


if __name__ == "__main__":
    lines = read_input_file()
    print(count_safe_reports(lines))
    print(count_safe_reports_part_two(lines))
