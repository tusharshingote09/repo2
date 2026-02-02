# List as a Queue (FIFO)
from collections import deque

queue = deque()

# Enqueue elements into the queue
queue.append(1)
queue.append(2)
queue.append(3)
print("Queue:", queue)

# Dequeue elements from the queue
dequeued_element = queue.popleft()
print("Dequeued element:", dequeued_element)
print("Queue after dequeue:", queue)
