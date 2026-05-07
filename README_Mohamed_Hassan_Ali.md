# OOP Foundations for Data Structures Assignment

## Concept Questions

### 1. What is the role of a class in a linked list?

A class is used as a blueprint for creating objects.

In a linked list, the Node class is used to create nodes. Each node stores data and has a next part that points to another node.

The LinkedList class is used to manage the whole linked list. It helps us add values, display values, and search for values.

### 2. What is the difference between a node and a linked list?

A node is one part of the linked list. It stores one value and points to the next node.

A linked list is the full structure made up of many connected nodes.

So a node is a single item, while a linked list is the full chain of nodes.

### 3. Why do we use None in next?

We use None in next to show that the node is not pointing to another node.

For example, the last node has next as None because there is no node after it.

This helps the program know where the linked list ends.

### 4. How is a linked list different from a Python list?

A Python list is built into Python. We can access items directly using their position, like list[0].

A linked list is different because it is made of nodes. Each node points to the next node.

In a linked list, we usually start from the first node and move one by one until we find what we want.

### 5. Why is OOP useful for data structures?

OOP is useful because it helps organize code clearly.

For example, we can put node information inside the Node class and linked list operations inside the LinkedList class.

This makes the code easier to read, reuse, and improve later.
