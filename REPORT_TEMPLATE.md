# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: GridRestore / ShipSmart / BloodLink
- Student A (Parts 1, 2, 3, 7): Jorge Flores
- Student B (Parts 4, 5, 6): Aidan Barry
- Why we chose this project (2-3 sentences): Both partners in the group discussed what to do for the final project. The Shipsmart project stood out to both partners and they have agreed to take on the responsibility.

## 2. Links
- Live app (Streamlit Community Cloud): https://shipsmart-cpsc335-ybscn2jxwbbvqfjrnekbf2.streamlit.app/
- GitHub repository: https://github.com/jflower29/ShipSmart-cpsc335

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).
<img width="704" height="204" alt="Screenshot 2026-11-30 at 7 48 20 PM" src="https://github.com/user-attachments/assets/6aaf461e-2926-49f6-adaa-b71c17888a5c" />

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index |O(n)|Loops through the record once|
| 2 | merge_sort |O(n log n)|Divides the list in half and merges the sorted portions|
| 2 | lower_bound |O(log n)|Binary search divides in half during each iteration|
| 3 | MinHeap.push / pop |O(log n)|Item moves up or down from the heap|
| 4 | greedy_select |O(n log n)|Sorts item by value to weight ratio and checks each item|
| 5 | dp_select |O(n * e)|Dynamic programming table for each item and capacity value|
| 6 | bfs_reachable | O(n + e)|Visits each vertex and examines edges|
| 6 | dijkstra |O((n + e)log n)|Graph edges and uses mini-heap to find closest vertex|
| 6 | mst_kruskal |O(n log n)|Sorts all edges by cost before using union find to build spanning tree|
| 7 | kmp_search |O(n + m)|Build LPS array and search the text without repeatedly checking matched characters|
| 8 | tour_brute_force |O(n! * n)|Check every possible ordering of delivery stops and cost of each route|
| 8 | tour_heuristic |O(n^3) |Uses the nearest neighbor then check route reversal per improvement pass|

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:
- What ratio do you see when n doubles? The execution time for merge sort changes when the input size doubling every time, the lower bound stays around the same time because it only adds one extra binary search step
- Does it match your Big-O? If not, why might that be? The result do somewhat match. Merge sort should almost double every time the input size double and lower bound should slightly increase because of O(log n).

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

Greedy chooses item A, giving it a value of 30, while dynamic programming chooses items B and C. They receive a total value of 50. Greedy makes decisions one item at a time without considering combinations, while DP compares different combinations to find the best overall value. DP gets a better result.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
  The heuristic route was 10 units longer than the exact route.
- In 2-3 sentences: why can't we use brute force for 50 stops?
  50 stops would give too many possible routes which would take a long time, which is why Heuristic is better to find a route faster.  

## 8. Limitations
Two limitations of your app or of the simulated data.

A limitation that appears is that the app uses simulated data and that may not accurately represent real world situations. Another is the app would appear slow the more locations or items are added.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Jorge: Student A, contributed with implementing the build index looking at the ID and finding duplicates. The sorting of records and binary search to find any matches. MiniHeap function that has the most urgent item go first. Lastly, the brute force and heuristic tour which tries every possible order of delivery location and finds a good route without checking for every possible arrangement. 

Aidan: For part 4, I implemented a greedy algorithm that selects items based on their value to weight ratio while making sure the total weight doesn't exceed the capacity. On part 5, I added dynamic programming to find the combination of items with the highest possible total value. Finally on part 6, I used BFS to find reachable nodes, dijkstra's algorithm to find the shortest paths, and kruskal's algorithm to find the minimum spanning tree. I tested these algorithms using sample inputs and checked that their outputs matched the results.
