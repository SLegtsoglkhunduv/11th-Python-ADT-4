# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0

for i in range(5):
    Queue.append(-1)
def IsEmpty():
    if NumberItems == 0:
        return True
    else:
        return False


def IsFull():
    if NumberItems == 5:
        return True
    else:
        return False


# Exercise 2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True


# Exercise 3
def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if IsEmpty():
        return -1
    temp = Queue[HeadPointer]
    HeadPointer += 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1

    return temp


# Exercise 4
def Peek():
    if IsEmpty():
        return -1
    return Queue[HeadPointer]
def ShowQueue():
    if IsEmpty():
        return ""
    result = ""
    pos = HeadPointer
    for count in range(NumberItems):
        if count > 0:
            result += " "
        result += str(Queue[pos])
        pos += 1
        if pos == 5:
            pos = 0
    return result


# Exercise 5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    Queue = [-1, -1, -1, -1, -1]
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    for song in Songs:
        Enqueue(song)
    played = []
    for i in range(Plays):
        next_song = Dequeue()
        if next_song == -1:
            break
        played.append(next_song)
        Enqueue(next_song)

    return played
