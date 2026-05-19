from __future__ import annotations
from dataclasses import dataclass, field


@dataclass(order=True, frozen=True)
class Node:
    freq: int
    char: str
    left: Node | None = None
    right: Node | None = None

    def __str__(self):
        return f"Node: {self.char}, Freq: {self.freq}"


@dataclass(frozen=True)
class MinHeap:
    data: list[Node] = field(default_factory=list)


def heapify_up(heap: MinHeap, index: int) -> MinHeap:
    """Move one heap value upward and return the fixed heap."""
    if index <= 0:
        return heap
    parent = (index - 1) // 2
    if heap.data[index] < heap.data[parent]:
        new_data = swap(heap.data, index, parent)
        return heapify_up(MinHeap(new_data), parent)
    return heap


def insert(heap: MinHeap, element: Node) -> MinHeap:
    """Return a new heap with element inserted."""
    new_data = heap.data + [element]
    return heapify_up(MinHeap(new_data), len(new_data) - 1)


def heapify_down(heap: MinHeap, index: int) -> MinHeap:
    """Move one heap value downward and return the fixed heap."""
    left = 2 * index + 1
    right = 2 * index + 2
    smallest = smallest_index(heap.data, index, left, right)

    if smallest != index:
        new_data = swap(heap.data, index, smallest)
        return heapify_down(MinHeap(new_data), smallest)
    return heap


def swap(data: list[Node], first: int, second: int) -> list[Node]:
    """Return a new list with the two indexes swapped."""
    if first == second:
        return data[:]
    if first > second:
        return swap(data, second, first)
    return data[:first] + [data[second]] + data[first + 1:second] + [data[first]] + data[second + 1:]


def smallest_index(data: list[Node], index: int, left: int, right: int) -> int:
    """Return the index of the smallest heap item among a parent and its children."""
    smallest = index
    if left < len(data) and data[left] < data[smallest]:
        smallest = left
    if right < len(data) and data[right] < data[smallest]:
        smallest = right
    return smallest


def extract_min(heap: MinHeap) -> tuple[MinHeap, Node]:
    """Return a heap without its smallest node, plus the smallest node."""
    if heap.data == []:
        raise IndexError("cannot extract from empty heap")
    if len(heap.data) == 1:
        return MinHeap([]), heap.data[0]

    smallest = heap.data[0]
    new_data = [heap.data[-1]] + heap.data[1:-1]
    return heapify_down(MinHeap(new_data), 0), smallest


def count_frequency(s: str) -> dict[str, int]:
    """Count the number of times each character appears in s."""
    return count_frequency_helper(s, 0, {})


def count_frequency_helper(s: str, index: int, frequency: dict[str, int]) -> dict[str, int]:
    """Recursively build a new frequency dictionary."""
    if index == len(s):
        return frequency
    char = s[index]
    old_count = frequency.get(char, 0)
    return count_frequency_helper(s, index + 1, frequency | {char: old_count + 1})


def create_priority_queue(frequency: dict[str, int]) -> MinHeap:
    """Build a heap from a character frequency dictionary."""
    return create_priority_queue_helper(list(frequency.items()), 0, MinHeap())


def create_priority_queue_helper(items: list[tuple[str, int]], index: int, heap: MinHeap) -> MinHeap:
    """Recursively insert frequency pairs into a heap."""
    if index == len(items):
        return heap
    char, freq = items[index]
    return create_priority_queue_helper(items, index + 1, insert(heap, Node(freq, char)))


def build_tree_from_queue(priority_queue: MinHeap) -> Node:
    """Build a Huffman tree from a priority queue."""
    if priority_queue.data == []:
        return Node(0, "")
    if len(priority_queue.data) == 1:
        return priority_queue.data[0]

    heap_after_first, first = extract_min(priority_queue)
    heap_after_second, second = extract_min(heap_after_first)
    combined = Node(first.freq + second.freq, first.char + second.char, first, second)
    return build_tree_from_queue(insert(heap_after_second, combined))


def build_tree(priority_queue: MinHeap) -> Node:
    """Compatibility wrapper for the starter function name."""
    return build_tree_from_queue(priority_queue)


def generate_codes(node: Node | None, prefix: str = "", code: dict | None = None) -> dict:
    """Return a dictionary mapping each tree character to its Huffman code."""
    if code is None:
        code = {}
    if node is None:
        return code
    if node.char == "" and node.freq == 0:
        return code
    if node.left is None and node.right is None:
        if prefix == "":
            return code | {node.char: "0"}
        return code | {node.char: prefix}

    left_codes = generate_codes(node.left, prefix + "0", code)
    return generate_codes(node.right, prefix + "1", left_codes)


def encode(s: str, codes: dict) -> str:
    """Encode a string using a dictionary of Huffman codes."""
    if s == "":
        return ""
    return codes[s[0]] + encode(s[1:], codes)


def decode(encoded_string: str, root: Node) -> str:
    """Decode a binary string using a Huffman tree."""
    if root.char == "" and root.freq == 0:
        return ""
    if root.left is None and root.right is None:
        return decode_single_leaf(encoded_string, root)
    return decode_helper(encoded_string, root, root, "")


def decode_single_leaf(encoded_string: str, root: Node) -> str:
    """Decode when the tree has only one real character."""
    if encoded_string == "":
        return ""
    return root.char + decode_single_leaf(encoded_string[1:], root)


def decode_helper(encoded_string: str, root: Node, current: Node, decoded: str) -> str:
    """Recursively walk the tree, restarting at the root after each leaf."""
    if encoded_string == "":
        if current.left is None and current.right is None:
            return decoded + current.char
        return decoded

    if current.left is None and current.right is None:
        return decode_helper(encoded_string, root, root, decoded + current.char)

    if encoded_string[0] == "0":
        return decode_helper(encoded_string[1:], root, current.left, decoded)
    return decode_helper(encoded_string[1:], root, current.right, decoded)


def huffman_encoding(s: str):
    # Do Not Change this function
    frequency = count_frequency(s)
    pq = create_priority_queue(frequency)
    root = build_tree_from_queue(pq)
    codes = generate_codes(root)
    encoded_string = encode(s, codes)
    decoded_string = decode(encoded_string, root)
    return encoded_string, decoded_string, codes
