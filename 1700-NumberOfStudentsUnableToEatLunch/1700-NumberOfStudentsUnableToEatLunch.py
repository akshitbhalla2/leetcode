# Last updated: 12/22/2026, 11:05:12 PM
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:

        # # Approach 1
        # # Time: O(n^3)
        # # Space: O(1)

        # size = len(sandwiches)

        # for i in range(size):
        #     sandwich = sandwiches[i]
        #     for j in range(size-i):
        #         student = students.pop(0)
        #         if sandwich == student:
        #             break
        #         students.append(student)
        #     else:
        #         return size - i

        # return 0

        # # Approach 2
        # # Time: O(n^3)
        # # Space: O(1)

        # count = 0
        # while True:

        #     if sandwiches[0] == students[0]:
        #         sandwiches.pop(0)
        #         students.pop(0)
        #         count = 0

        #     else:
        #         students.append(students.pop(0))
        #         count += 1

        #     if count == len(students):
        #         break

        # return count

        # Approach 3
        # Time: O(n)
        # Space: O(1)

        counts = [0, 0]
        for s in students:
            counts[s] += 1

        for i, sandwich in enumerate(sandwiches):
            if counts[sandwich] == 0:
                return len(sandwiches) - i
            counts[sandwich] -= 1

        return 0
