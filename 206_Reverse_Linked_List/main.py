class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        reversed_head = None
        node = head

        while node is not None:
            next_node = node.next
            node.next = reversed_head
            reversed_head = node
            node = next_node

        return reversed_head
