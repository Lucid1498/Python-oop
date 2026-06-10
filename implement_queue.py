# This code implements a simple Queue data structure in Python. 
# The Queue class has methods to enqueue (add) items, dequeue (remove) items, check if the queue is empty, and display the contents of the queue. 
# The example at the end demonstrates how to use the Queue class.

# implementQueue.py

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)
        print(f"Enqueued: {item}")

    def dequeue(self):
        if not self.is_empty():
            item = self.queue.pop(0)
            print(f"Dequeued: {item}")
            return item
        else:
            print("Queue is empty, cannot dequeue.")

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        print("Queue:", self.queue)

# Example
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.display()
q.dequeue()
q.display()
print("Is queue empty?", q.is_empty())
