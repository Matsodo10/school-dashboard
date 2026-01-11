def note_to_number(n):
    n = n.strip()

    if "-" in n and len(n) == 3 and n[0].isdigit():
        return (int(n[0]) + int(n[2])) / 2
    elif n.endswith("+"):
        return float(n[:-1]) - 0.3
    elif n.endswith("-"):
        return float(n[:-1]) + 0.3
    else:
        return float(n)


def average(notes):
    if not notes:
        return None
    nums = [note_to_number(n) for n in notes]
    return round(sum(nums) / len(nums), 2)


def final_grade(written, oral, w_written=50, w_oral=50):
    if not written or not oral:
        return None
    return round(
        average(written) * (w_written / 100) +
        average(oral) * (w_oral / 100), 2
    )


def status(grade):
    if grade is None:
        return None
    if grade >= 4.0:
        return "critical"
    elif grade >= 3.5:
        return "warning"
    return "ok"
