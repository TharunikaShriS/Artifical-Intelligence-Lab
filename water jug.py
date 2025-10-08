from collections import deque

def water_jug(a_cap, b_cap, target):
    visited = set()                 # to avoid repeating states
    q = deque()                     # queue for BFS
    q.append((0, 0))                 # start with both jugs empty

    while q:
        a, b = q.popleft()

        # If already visited, skip
        if (a, b) in visited:
            continue
        visited.add((a, b))

        print(f"Jug A: {a}, Jug B: {b}")   # print state

        # Goal reached
        if a == target or b == target:
            print("\nTarget reached!")
            return

        # Possible moves:
        q.append((a_cap, b))        # fill jug A
        q.append((a, b_cap))        # fill jug B
        q.append((0, b))            # empty jug A
        q.append((a, 0))            # empty jug B

        # pour A -> B
        pour = min(a, b_cap - b)
        q.append((a - pour, b + pour))

        # pour B -> A
        pour = min(b, a_cap - a)
        q.append((a + pour, b - pour))


# Example: Jug A = 4L, Jug B = 3L, Target = 2L
water_jug(4, 3, 2)
