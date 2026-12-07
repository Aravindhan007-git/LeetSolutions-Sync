# Sort List

| Field | Value |
|-------|-------|
| Difficulty | Medium |
| Platform | Leetcode |
| Problem ID | `lc-sort-list` |
| Topics | Linked List, Two Pointers, Divide and Conquer, Sorting, Merge Sort |
| Solved | 2026-12-07 |
| Runtime | 27 ms (beats 93.26229999999998%) |
| Memory | 40.6 MB (beats 86.12830000000001%) |

## Problem Statement

Given the `head` of a linked list, return _the list after sorting it in **ascending order**_.

 

**Example 1:**

**Input:** head = [4,2,1,3]
**Output:** [1,2,3,4]

**Example 2:**

**Input:** head = [-1,5,3,4,0]
**Output:** [-1,0,3,4,5]

**Example 3:**

**Input:** head = []
**Output:** []

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 5 * 104]`.

	- `-105 <= Node.val <= 105`

 

**Follow up:** Can you sort the linked list in `O(n logn)` time and `O(1)` memory (i.e. constant space)?

## Solutions

```Python3
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        res = []
        while temp:
            res.append(temp.val)
            temp = temp.next
        h = None
        res = sorted(res)
        
        i = 0
        temp = head
        while temp:
            temp.val = res[i]
            i+=1
            temp = temp.next
        return head
```
