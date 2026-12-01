"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    index = {}
    duplicates = []

    for record in records:
        value = record[key]

        if value in index:
            if value not in duplicates:
                duplicates.append(value)
        else:
            index[value] = record

    return index, duplicates

    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    raise NotImplementedError("Part 1: build_index")


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return list(items)

    # Step 2: Divide the list into two halves.
    middle = len(items) // 2

    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)

    # Step 3: Merge the two sorted halves.
    merged = []

    first = 0
    second = 0

    while first < len(left) and second < len(right):

        if key(left[first]) <= key(right[second]):
            merged.append(left[first])
            first += 1

        else:
            merged.append(right[second])
            second += 1

    # Add any remaining items from the left half.
    while first < len(left):
        merged.append(left[first])
        first += 1

    # Add any remaining items from the right half.
    while second < len(right):
        merged.append(right[second])
        second += 1

    return merged

    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    raise NotImplementedError("Part 2: merge_sort")


def lower_bound(sorted_items, target, key=lambda x: x):
    lo = 0
    hi = len(sorted_items)

    while lo < hi:

        mid = (lo + hi) // 2

        if key(sorted_items[mid]) < target:
            lo = mid + 1

        else:
            hi = mid

    return lo

    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    raise NotImplementedError("Part 2: lower_bound")


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
                # Create an entry
        entry = (priority, self._count, item)
        self._count += 1

        # Add the entry to the end
        self._a.append(entry)

        # Start at the last position
        child = len(self._a) - 1

        # Move the entry upward if needed
        while child > 0:
            parent = (child - 1) // 2

            if self._a[child][:2] < self._a[parent][:2]:
                self._a[child], self._a[parent] = (
                    self._a[parent],
                    self._a[child]
                )
                child = parent
            else:
                break

        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        raise NotImplementedError("Part 3: MinHeap.push")

    def peek(self):
        if len(self._a) == 0:
            raise IndexError("Heap is empty")

        return (self._a[0][0], self._a[0][2])

        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        raise NotImplementedError("Part 3: MinHeap.peek")

    def pop(self):
        if len(self._a) == 0:
            raise IndexError("Heap is empty")

        # Save the smallest item
        smallest = self._a[0]

        # Remove the last item
        last = self._a.pop()

        # If items remain, move the last item to the top
        if len(self._a) > 0:
            self._a[0] = last

            parent = 0

            # Move the top entry downward
            while True:
                left = 2 * parent + 1
                right = 2 * parent + 2
                smallest_child = parent

                # Check the left child
                if left < len(self._a):
                    if self._a[left][:2] < self._a[smallest_child][:2]:
                        smallest_child = left

                # Check the right child
                if right < len(self._a):
                    if self._a[right][:2] < self._a[smallest_child][:2]:
                        smallest_child = right

                # Stop if the parent is already smaller
                if smallest_child == parent:
                    break

                # Swap parent and child
                self._a[parent], self._a[smallest_child] = (
                    self._a[smallest_child],
                    self._a[parent]
                )

                parent = smallest_child

        return (smallest[0], smallest[2])

        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        raise NotImplementedError("Part 3: MinHeap.pop")


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    def get_ratio(item):
        return -(item["value"] / item["weight"])
    ordered = merge_sort(items, key=get_ratio)
    chosen_ids = []
    total_value = 0
    total_weight = 0

    for item in ordered:
        weight = item["weight"]
        value = item["value"]
        if total_weight + weight <= capacity:
            chosen_ids.append(item["id"])
            total_weight += weight
            total_value += value
    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)
    best = []
    for i in range(n + 1):
        row = []
        for c in range(capacity + 1):
            row.append(0)
        best.append(row)

    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for c in range(capacity + 1):
            # Option 1: Skip the item
            best[i][c] = best[i - 1][c]
            # Option 2: Take the item if it fits
            if weight <= c:
                take_value = best[i - 1][c - weight] + value
                if take_value > best[i][c]:
                    best[i][c] = take_value

    # Find which items were selected
    chosen_ids = []
    total_weight = 0
    total_value = best[n][capacity]
    c = capacity

    for i in range(n, 0, -1):
        if best[i][c] != best[i - 1][c]:
            item = items[i - 1]
            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            c -= item["weight"]

    # Reverse the IDs to match the original items list order
    chosen_ids.reverse()

    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    visited = {}
    queue = deque()
    visited[start] = 0
    queue.append(start)

    while queue:
        current = queue.popleft()
        for neighbor, weight in graph.get(current, []):
            if blocked_edge is not None:
                if (current, neighbor) == blocked_edge:
                    continue
                if (neighbor, current) == blocked_edge:
                    continue

            # Visit the neighbor if haven't visited it
            if neighbor not in visited:
                visited[neighbor] = visited[current] + 1
                queue.append(neighbor)
    return visited


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {}
    prev = {}
    heap = MinHeap()

    dist[start] = 0
    prev[start] = None
    heap.push(0, start)
    while len(heap) > 0:
        current_dist, current = heap.pop()

        # Skip outdated entries in the heap
        if current_dist > dist[current]:
            continue

        # Check all neighbors
        for neighbor, weight in graph.get(current, []):

            new_dist = current_dist + weight

            # If shorter path, update it
            if neighbor not in dist or new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = current
                heap.push(new_dist, neighbor)
    return dist, prev

def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    def get_cost(edge):
        return edge[2]

    sorted_edges = merge_sort(edges, key=get_cost)

    # Create the union find structures
    parent = {}
    rank = {}
    for node in nodes:
        parent[node] = node
        rank[node] = 0

    # Find root of a node
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    # Combine two different components
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    tree_edges = []
    total_cost = 0

    # Add edges that don't create a cycle
    for u, v, cost in sorted_edges:
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost
            if len(tree_edges) == len(nodes) - 1:
                break

    return tree_edges, total_cost


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    # Empty pattern returns no matches
    if len(pattern) == 0:
        return []

    # Step 1: Build the LPS array
    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    # Step 2: Search the text
    results = []

    i = 0
    j = 0

    while i < len(text):

        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            results.append(i - j)

            # Continue searching for overlapping matches
            j = lps[j - 1]

        elif i < len(text) and text[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return results

    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    raise NotImplementedError("Part 7: kmp_search")


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    if len(stops) == 0:
        return ([start], 0)

    best_order = None
    best_cost = float("inf")

    # Try every possible order of stops
    for arrangement in permutations(stops):

        # Create a route beginning at start
        order = [start] + list(arrangement)

        # Calculate the total route cost
        cost = tour_cost(order, dist)

        # Save the cheapest route
        if cost < best_cost:
            best_cost = cost
            best_order = order

    return (best_order, best_cost)


    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    raise NotImplementedError("Part 8: tour_brute_force")


def tour_heuristic(start, stops, dist):
    if len(stops) == 0:
        return ([start], 0)

    # Make a list of locations we still need to visit
    unvisited = list(stops)

    # Start the route at the starting location
    order = [start]

    current = start

    # STEP 1: NEAREST NEIGHBOR
    while len(unvisited) > 0:

        nearest = None
        nearest_distance = float("inf")

        # Find the closest unvisited location
        for stop in unvisited:

            distance = dist[(current, stop)]

            if distance < nearest_distance:
                nearest_distance = distance
                nearest = stop

        # Visit the nearest location
        order.append(nearest)

        unvisited.remove(nearest)

        current = nearest

    # STEP 2: 2-OPT IMPROVEMENT
    improved = True

    while improved:

        improved = False

        best_cost = tour_cost(order, dist)

        # Keep the starting location fixed
        for i in range(1, len(order) - 1):

            for j in range(i + 1, len(order)):

                # Reverse a section of the route
                new_order = (
                    order[:i]
                    + order[i:j + 1][::-1]
                    + order[j + 1:]
                )

                new_cost = tour_cost(new_order, dist)

                # Keep the new route if it is shorter
                if new_cost < best_cost:

                    order = new_order
                    best_cost = new_cost
                    improved = True

    return (order, tour_cost(order, dist))

    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    raise NotImplementedError("Part 8: tour_heuristic")


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
