"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        nodes = {}

        h = head
        dummyHead = Node(head.val)
        curr = dummyHead
        index = 0

        while head:
            nodes[head] = curr
            if head.next:            
                next_copy = Node(head.next.val)
                curr.next = next_copy
            head = head.next
            curr = curr.next
            index += 1

        head = h
        curr = dummyHead

        while head:
            if head.random:
                curr.random = nodes[head.random]
            head = head.next
            curr = curr.next

        return dummyHead



        # Copy the node with just next, retaining random pointer. and their      actual value. We go keep a dictionary of a new as position / what node

        