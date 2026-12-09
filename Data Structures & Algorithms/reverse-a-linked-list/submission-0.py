# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack = []

        stop = False
        
        newHead = head

        while stop == False:
            if newHead != None:
                stack.append(newHead.val)
                newHead = newHead.next
            else:
                stop = True
        

        if head == []:
            return []

        if len(stack) > 0:
            res = ListNode()

            newListHead = res

            while len(stack) != 0:
                newListHead.val = stack.pop()
                if len(stack) != 0:
                    newListHead.next = ListNode()
                newListHead = newListHead.next
        
            return res

            

            


        