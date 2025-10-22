"""
Given the head of a linked list, remove the nth node from the end of the list and return its head.
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    def toString(self):
        returnString = "[" + str(self.val)
        nextNode = self.next
        while nextNode is not None:
            returnString += "," + str(nextNode.val)
            nextNode = nextNode.next
        returnString += "]"
        return returnString



class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Send explorer to go n nodes from head
        count = 1
        left = head
        right = left.next

        while right:
            right = right.next
            if count > n:
                left = left.next
            count += 1
        
        if n == count: # Head of list is to be removed
            return left.next
        else:
            left.next = left.next.next
        
        return head
    
solution = Solution()
# headNode = ListNode(val=1, next=ListNode(val=2, next=ListNode(val=3, next=ListNode(val=4, next=ListNode(val=5, next=None)))))
# headNode = solution.removeNthFromEnd(head = headNode, n = 2)
# print(f"input: list = [1,2,3,4,5], n = 2; Expected: [1,2,3,5]; Output: {headNode.toString() if headNode else "[]"}")
# headNode = ListNode(val=1, next=None)
# headNode = solution.removeNthFromEnd(head = headNode, n = 1)
# print(f"input: list = [1], n = 1; Expected: []; Output: {headNode.toString() if headNode else "[]"}")
# headNode = ListNode(val=1, next=ListNode(val=2, next=None))
# headNode = solution.removeNthFromEnd(head = headNode, n = 1)
# print(f"input: list = [1,2], n = 1; Expected: [1]; Output: {headNode.toString() if headNode else "[]"}")
