import heapq
from itertools import count

class Node(object):
    def __init__(self, val, letter="", left=None, right=None):
        self.val = val
        self.letter = letter
        self.left = left
        self.right = right

def encode(s):
    freq = {}

    # Calculate frequency of each character
    for letter in s:
        freq[letter] = freq.get(letter, 0) + 1
    
    # Create a priority queue (min-heap) with a unique counter
    counter = count()  # Unique sequence generator
    q = []
    for k, v in freq.items():
        n = Node(v, k)
        heapq.heappush(q, (v, next(counter), n))  # Add (frequency, unique_id, node) to heap
    
    # Build the Huffman tree
    while len(q) > 1:
        v1, _, n1 = heapq.heappop(q)  # Pop two smallest nodes
        v2, _, n2 = heapq.heappop(q)
        new_v = v1 + v2
        new_node = Node(new_v, "", n1, n2)  # Combine nodes
        heapq.heappush(q, (new_v, next(counter), new_node))  # Push new node with unique_id
    
    # The root of the Huffman tree
    top = q[0][2]

    # Generate the encryption key (Huffman encoding)
    encryption_key = {}

    def encode_tree(root, code_so_far):
        if root.letter != "":  # It's a leaf node
            encryption_key[root.letter] = code_so_far
            return
        
        if root.left is not None:
            encode_tree(root.left, code_so_far + "0")
        if root.right is not None:
            encode_tree(root.right, code_so_far + "1")
    
    encode_tree(top, "")

    print(encryption_key)

# Test the function
to_encode = "aaaaabccccccddd"
encode(to_encode)
