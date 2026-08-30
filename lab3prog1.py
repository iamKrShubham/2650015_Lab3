import time
import random
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:

    def __init__(self):
        self.root = None

   
    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    
    def get_balance(self, node):
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

   
    def update_height(self, node):
        node.height = 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )


    def right_rotate(self, z):

        y = z.left
        temp = y.right

        y.right = z
        z.left = temp

        self.update_height(z)
        self.update_height(y)

        return y


    def left_rotate(self, z):

        y = z.right
        temp = y.left

        y.left = z
        z.right = temp

        self.update_height(z)
        self.update_height(y)

        return y

   
    def insert_node(self, node, key):

       
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self.insert_node(node.left, key)

        elif key > node.key:
            node.right = self.insert_node(node.right, key)

        else:
           
            return node

    
        self.update_height(node)

        balance = self.get_balance(node)

        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

  
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def insert(self, key):
        self.root = self.insert_node(self.root, key)

 
    def minimum_node(self, node):

        current = node

        while current.left is not None:
            current = current.left

        return current


    def delete_node(self, node, key):

        if node is None:
            return None

        # Search for the node
        if key < node.key:
            node.left = self.delete_node(node.left, key)

        elif key > node.key:
            node.right = self.delete_node(node.right, key)

        else:

            # Node has no left child
            if node.left is None:
                return node.right

            # Node has no right child
            if node.right is None:
                return node.left

            # Node has two children
            temp = self.minimum_node(node.right)

            node.key = temp.key

            node.right = self.delete_node(
                node.right,
                temp.key
            )


        self.update_height(node)

        balance = self.get_balance(node)

        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)

        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)

  
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def delete(self, key):
        self.root = self.delete_node(self.root, key)
      
    def inorder(self, node, result=None):

        if result is None:
            result = []

        if node is not None:
            self.inorder(node.left, result)
            result.append(node.key)
            self.inorder(node.right, result)

        return result

    def search(self, key):

        current = self.root

        while current is not None:

            if key == current.key:
                return True

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return False

    def count_nodes(self, node):

        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def display(self, node, level=0, position="Root"):

        if node is None:
            return

        print(
            "    " * level
            + f"{position}: {node.key} "
            + f"(Height={node.height}, "
            + f"BF={self.get_balance(node)})"
        )

        self.display(
            node.left,
            level + 1,
            "L"
        )

        self.display(
            node.right,
            level + 1,
            "R"
        )

class BSTNode:

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    def insert_node(self, node, key):

        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self.insert_node(
                node.left,
                key
            )

        elif key > node.key:
            node.right = self.insert_node(
                node.right,
                key
            )

        return node

    def insert(self, key):
        self.root = self.insert_node(
            self.root,
            key
        )

    def search(self, key):

        current = self.root

        while current is not None:

            if key == current.key:
                return True

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return False

def read_input():

    try:

        with open("input.txt", "r") as file:
            data = file.read().split()

        numbers = [int(x) for x in data]

        
        numbers = numbers[:20]

        if len(numbers) < 20:
            print(
                f"Warning: input.txt contains only "
                f"{len(numbers)} values."
            )

        return numbers

    except FileNotFoundError:

        print("input.txt not found.")
        return []

def write_output(data):

    with open("output.txt", "w") as file:

        file.write("In-order traversal:\n")

        for value in data:
            file.write(str(value) + " ")

    print("\nFinal traversal saved in output.txt")

def plot_height_vs_nodes(numbers):

    avl = AVLTree()

    node_counts = []
    heights = []

    for value in numbers:

        avl.insert(value)

        nodes = avl.count_nodes(avl.root)
        height = avl.get_height(avl.root)

        node_counts.append(nodes)
        heights.append(height)

    plt.figure(figsize=(8, 5))

    plt.plot(
        node_counts,
        heights,
        marker="o"
    )

    plt.xlabel("Number of Nodes")
    plt.ylabel("Height")

    plt.title(
        "AVL Tree: Height vs Number of Nodes"
    )

    plt.grid(True)

    plt.show()

def compare_search_time(numbers):

   
    avl = AVLTree()

    for value in numbers:
        avl.insert(value)

    
    bst = BST()

    for value in numbers:
        bst.insert(value)

   
    search_keys = numbers.copy()

  
    random.shuffle(search_keys)

    start = time.perf_counter()

    for key in search_keys:
        avl.search(key)

    avl_time = time.perf_counter() - start

    start = time.perf_counter()

    for key in search_keys:
        bst.search(key)

    bst_time = time.perf_counter() - start

   
    avl_time_us = avl_time * 1_000_000
    bst_time_us = bst_time * 1_000_000

    
    print("       SEARCH TIME COMPARISON")
    

    print(
        f"AVL Search Time : "
        f"{avl_time_us:.4f} microseconds"
    )

    print(
        f"BST Search Time : "
        f"{bst_time_us:.4f} microseconds"
    )

    trees = ["AVL Tree", "BST"]
    times = [avl_time_us, bst_time_us]

    plt.figure(figsize=(8, 5))

    plt.bar(trees, times)

    plt.xlabel("Tree")
    plt.ylabel("Search Time (microseconds)")

    plt.title(
        "AVL Tree vs BST Search Time"
    )

    plt.grid(axis="y")

    plt.show()

def main():

    
    print("          AVL TREE PROGRAM")
    
    numbers = read_input()

    if len(numbers) == 0:
        return

    print("\nValues used to construct AVL Tree:")
    print(numbers)

    print(
        f"\nNumber of values used: {len(numbers)}"
    )

  
    avl = AVLTree()

    print("             INSERTION")

    for value in numbers:

        avl.insert(value)

        print(
            f"\nAfter inserting {value}:"
        )

        print(
            f"Tree Height = "
            f"{avl.get_height(avl.root)}"
        )

        print(
            f"Root Balance Factor = "
            f"{avl.get_balance(avl.root)}"
        )
    
    print("          FINAL AVL TREE")
    

    avl.display(avl.root)

    inorder_result = avl.inorder(avl.root)

    print("\nIn-order Traversal:")
    print(inorder_result)
  
    write_output(inorder_result)

    delete_value = numbers[-1]

    
    print("             DELETION")
    

    print(
        f"Deleting value: {delete_value}"
    )

    print(
        f"Height before deletion: "
        f"{avl.get_height(avl.root)}"
    )

    print(
        f"Root BF before deletion: "
        f"{avl.get_balance(avl.root)}"
    )

    avl.delete(delete_value)

    print(
        f"\nHeight after deletion: "
        f"{avl.get_height(avl.root)}"
    )

    print(
        f"Root BF after deletion: "
        f"{avl.get_balance(avl.root)}"
    )
    

    print("\nAVL Tree after deletion:")

    avl.display(avl.root)
    

    final_inorder = avl.inorder(avl.root)

    print("\nIn-order after deletion:")
    print(final_inorder)

  
    write_output(final_inorder)

    print(
        "\nDisplaying Height vs Number of Nodes graph..."
    )

    plot_height_vs_nodes(numbers)

    print(
        "\nComparing AVL and BST search time..."
    )

    compare_search_time(numbers)

    
    print("          PROGRAM COMPLETED")
    

if __name__ == "__main__":
    main()
