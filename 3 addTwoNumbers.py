from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(0)
        current = head

        while l1 or l2:
            # Add the digit from the first list's node, if it exists
            if (l1):
                current.val += l1.val
                l1 = l1.next
            # Add the digit from the second list's node, if it exists
            if (l2):
                current.val += l2.val
                l2 = l2.next
            # Handle the sum being >= 10 and create the next node
            if current.val >= 10:
                current.val -= 10
                current.next = ListNode(1)
            else:
                # If both source lists are finished, end addition.
                if not l1 and not l2:
                    break
                current.next = ListNode(0)
            
            # Prepare for the next digit
            current = current.next

        return head

node1 = ListNode(2)
node2 = ListNode(3)
node3 = ListNode(4)

node1.next = node2
node2.next = node3

head1 = node1

node4 = ListNode(5)
node5 = ListNode(6)
node6 = ListNode(4)

node4.next = node5
node5.next = node6

head2 = node4

solution = Solution()
currentHead = solution.addTwoNumbers(head1, head2)
while currentHead:
    print(currentHead.val, end="")
    currentHead = currentHead.next