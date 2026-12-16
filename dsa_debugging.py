array=[50,40,30,20,10]

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
    
class LinkedList:
    def __init__(self):
        self.head=None
    
    
    def appends(self,data):
        new_node=Node(data)
        if self.head==None:
            self.head=new_node
            return
        current=self.head
        while current.next:
            current=current.next
        current.next=new_node
        current.prev=current
            
        
    def display(self):
        current=self.head
        while current:
            prev_data = current.prev.data if current.prev else None
            next_data = current.next.data if current.next else None

            print(f"{prev_data} <-- {current.data} --> {next_data}")

            current = current.next

        
ll_1=[i for i in range(0,50,5)]

ll_main=LinkedList()

for i in ll_1:
    ll_main.appends(i)

ll_main.display()
            
            
            
        
            
            
            