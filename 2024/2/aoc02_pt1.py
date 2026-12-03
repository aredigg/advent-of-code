with open('aoc02.text', 'r') as aoc_file:
    safe_reports = 0
    for line in aoc_file:
        report = line.strip().split()
        previous_level = -1
        trend = 0
        safe = True
        for level in report:
            if previous_level == -1:
                previous_level = int(level)
                continue
            if safe and trend == 0:
                trend = int(level) - previous_level
                previous_level = int(level)
                if trend == 0 or abs(trend) > 3:
                    safe = False
                continue
            if safe:
                new_trend = int(level) - previous_level
                if trend < 0 and new_trend > 0:
                    safe = False
                if trend > 0 and new_trend < 0:
                    safe = False
                if new_trend == 0 or abs(new_trend) > 3:
                    safe = False
            trend = int(level) - previous_level
            previous_level = int(level)
        if (safe):
            safe_reports += 1
    print(safe_reports)
