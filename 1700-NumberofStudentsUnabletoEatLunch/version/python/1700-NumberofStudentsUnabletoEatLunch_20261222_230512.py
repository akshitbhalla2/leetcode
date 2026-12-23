# Last updated: 12/22/2026, 11:05:12 PM
1class Solution:
2    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
3
4        # # Approach 1
5        # # Time: O(n^3)
6        # # Space: O(1)
7
8        # size = len(sandwiches)
9
10        # for i in range(size):
11        #     sandwich = sandwiches[i]
12        #     for j in range(size-i):
13        #         student = students.pop(0)
14        #         if sandwich == student:
15        #             break
16        #         students.append(student)
17        #     else:
18        #         return size - i
19
20        # return 0 
21
22        # # Approach 2
23        # # Time: O(n^3)
24        # # Space: O(1)
25
26        # size = len(sandwiches)
27
28        # count = 0
29        # while True:
30
31        #     if sandwiches[0] == students[0]:
32        #         sandwiches.pop(0)
33        #         students.pop(0)
34        #         count = 0
35            
36        #     else:
37        #         students.append(students.pop(0))
38        #         count += 1
39            
40        #     if count == len(students):
41        #         break
42
43        # return count
44
45        # Approach 3
46        # Time: O(n)
47        # Space: O(1)
48
49        counts = [0, 0]
50        for s in students:
51            counts[s] += 1
52
53        for i, sandwich in enumerate(sandwiches):
54            if counts[sandwich] == 0:
55                return len(sandwiches) - i
56            counts[sandwich] -= 1
57
58        return 0
59
60
61                