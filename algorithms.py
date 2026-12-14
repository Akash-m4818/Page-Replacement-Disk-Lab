"""Core algorithms for Page & Disk Lab."""


def page_replacement(refs, frame_count, algorithm):
    """Return (step_history, hits, faults) for FIFO, LRU, or OPTIMAL."""
    algorithm = algorithm.upper()
    if algorithm not in ("FIFO", "LRU", "OPTIMAL"):
        raise ValueError("Choose FIFO, LRU, or OPTIMAL.")
    if frame_count < 1:
        raise ValueError("Frame count must be at least 1.")
    if not refs:
        raise ValueError("Reference string cannot be empty.")

    frames, lru_order, history = [], [], []
    hits = faults = 0

    for index, page in enumerate(refs):
        hit = page in frames

        if hit:
            hits += 1
        else:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            elif algorithm == "FIFO":
                frames.pop(0)
                frames.append(page)
            elif algorithm == "LRU":
                victim = lru_order[0]
                frames[frames.index(victim)] = page
            else:  # OPTIMAL
                future = refs[index + 1:]
                distances = [
                    future.index(resident) if resident in future else float("inf")
                    for resident in frames
                ]
                victim_index = distances.index(max(distances))
                frames[victim_index] = page

        if algorithm == "LRU":
            if page in lru_order:
                lru_order.remove(page)
            lru_order.append(page)

        history.append({
            "Step": index + 1,
            "Page": page,
            "Result": "HIT" if hit else "FAULT",
            "Frames": frames.copy(),
        })

    return history, hits, faults


def disk_scheduling(requests, head, algorithm, disk_size=200, direction="Right"):
    """Return (service_order, head_path, total_movement) for FCFS, SSTF, or SCAN."""
    algorithm = algorithm.upper()
    if algorithm not in ("FCFS", "SSTF", "SCAN"):
        raise ValueError("Choose FCFS, SSTF, or SCAN.")
    if not requests:
        raise ValueError("Request queue cannot be empty.")
    if disk_size < 2 or not 0 <= head < disk_size:
        raise ValueError("Invalid disk size or initial head position.")
    if any(not 0 <= request < disk_size for request in requests):
        raise ValueError("Every request must be within the disk boundaries.")
    if direction not in ("Right", "Left"):
        raise ValueError("Direction must be Right or Left.")

    if algorithm == "FCFS":
        order = requests.copy()
    elif algorithm == "SSTF":
        remaining, order, current = requests.copy(), [], head
        while remaining:
            nearest = min(remaining, key=lambda value: (abs(value - current), value))
            order.append(nearest)
            remaining.remove(nearest)
            current = nearest
    else:  # SCAN
        left = sorted(request for request in requests if request < head)
        right = sorted(request for request in requests if request >= head)
        if direction == "Right":
            route = right + [disk_size - 1] + left[::-1]
        else:
            route = left[::-1] + [0] + right
        order = []
        for cylinder in route:
            if not order or order[-1] != cylinder:
                order.append(cylinder)

    path = [head] + order
    movement = sum(abs(path[i + 1] - path[i]) for i in range(len(path) - 1))
    return order, path, movement
