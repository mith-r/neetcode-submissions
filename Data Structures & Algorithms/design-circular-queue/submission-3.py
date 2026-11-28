class MyCircularQueue:

    def __init__(self, k: int):

        self.queue = [-1] * k

        self.front = -1
        self.back = -1

        self.size = 0
        

    def enQueue(self, value: int) -> bool:
        if self.size == len(self.queue):
            return False
            
        if self.back == len(self.queue)-1:
            self.back = 0 
        else:
            self.back += 1

        self.queue[self.back] = value
        
        if self.front == -1:
            self.front = 0
        
        self.size += 1

        print(self.queue)
        
        return True
        

    def deQueue(self) -> bool:
        if self.size == 0:
            return False
        
        self.queue[self.front] = -1

        if self.front == len(self.queue)-1:
            self.front = 0
        else:
            self.front += 1
        
        self.size -= 1

        print(self.queue)
        return True
        

    def Front(self) -> int:
        if self.size == 0:
            return -1
        
        return self.queue[self.front]
        

    def Rear(self) -> int:
        if self.size == 0:
            return -1
        
        return self.queue[self.back]
        

    def isEmpty(self) -> bool:

        return self.size == 0
        

    def isFull(self) -> bool:
        return self.size == len(self.queue)
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()