# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        # Step 1: Create dummy node
        dummy = ListNode(0)
        dummy.next = head

        # Step 2: Find the node BEFORE left
        prev = dummy

        for i in range(left - 1):
            prev = prev.next

        # Step 3: Start reversing at left
        curr = prev.next
        previous = None

        # Save the original left node
        tail = curr

        # Step 4: Reverse from left to right
        for i in range(right - left + 1):
            next_node = curr.next
            curr.next = previous
            previous = curr
            curr = next_node

        # Step 5: Reconnect the end
        tail.next = curr

        # Step 6: Reconnect the beginning
        prev.next = previous

        # Step 7: Return the linked list
        return dummy.next

        