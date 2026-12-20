# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
       self.val = val
       self.next = next
def addTwoNumbers( l1,l2):
        dummy=ListNode(0)
        current=dummy
        carry=0
        while l1 or l2 or carry:
           x=l1.val if l1 else 0
           y=l2.val if l2 else 0

           total=x+y+carry

           carry=total//10
           digit=total%10

           current.next=ListNode(digit)
           current=current.next

           if l1:
               l1=l1.next
           if l2:
               l2=l2.next
        return dummy.next



def create_list(numbers):
    head=None
    current=None

    for digit in reversed(numbers):
        new_node=ListNode(int(digit))

        if head is None:
             head=new_node
             current=new_node
        else:
            current.next=new_node
            current=new_node
    return head

def print_list(head):
    while head:
        print(head.val, end=" ")
        head=head.next
num1=input("enter the number:")
num2=input("enter the second number:")

l1=create_list(num1)
l2=create_list(num2)


result=addTwoNumbers(l1,l2)

print("result", end=" ")
print_list(result)