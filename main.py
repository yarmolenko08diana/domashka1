Queue = []
QueueStart = 0

def push(val):
    Queue.append(val)

def top():
    return Queue[QueueStart]

def pop():
    global QueueStart
    QueueStart += 1
    return Queue[QueueStart - 1]

def size():
    return len(Queue) - QueueStart