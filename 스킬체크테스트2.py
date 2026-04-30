import math

def solution(signals):
    n = len(signals)
    periods = []
    yellow_ranges = []

    for g, y, r in signals:
        total_period = g + y + r
        periods.append(total_period)
        yellow_ranges.append((g, g + y - 1))
    
    lcm_val = periods[0]
    for i in range(1, n):
        lcm_val = (lcm_val * periods[i]) // math.gcd(lcm_val, periods[i])
        
    for t in range(1, lcm_val + 1):
        is_all_yellow = True
        for i in range(n):
            current_pos = (t - 1) % periods[i]
            start_y, end_y = yellow_ranges[i]
            
            if not (start_y <= current_pos <= end_y):
                is_all_yellow = False
                break
        
        if is_all_yellow:
            return t
            
    return -1