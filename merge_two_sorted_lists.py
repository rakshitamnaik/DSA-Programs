class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = tail = ListNode(0)

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        tail.next = list1 if list1 else list2
        return dummy.next


def create_linked_list(values):
    dummy = tail = ListNode()

    for value in values:
        tail.next = ListNode(value)
        tail = tail.next

    return dummy.next


def list_to_values(head):
    values = []

    while head:
        values.append(head.val)
        head = head.next

    return values


if __name__ == "__main__":
    list1 = create_linked_list([1, 2, 4])
    list2 = create_linked_list([1, 3, 4])

    result = Solution().mergeTwoLists(list1, list2)
    print(f"list1: [1, 2, 4]")
    print(f"list2: [1, 3, 4]")
    print(f"merged: {list_to_values(result)}")
