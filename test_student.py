import unittest
from proj3 import (
    MinHeap,
    Node,
    build_tree_from_queue,
    count_frequency,
    create_priority_queue,
    decode,
    encode,
    extract_min,
    generate_codes,
    heapify_up,
    huffman_encoding,
    insert,
)


class TestStudentHuffman(unittest.TestCase):
    def test_heapify_up_moves_small_node_to_root(self):
        heap = MinHeap([Node(5, "x"), Node(2, "a")])
        fixed = heapify_up(heap, 1)

        self.assertEqual(fixed.data[0], Node(2, "a"))
        self.assertEqual(heap.data[0], Node(5, "x"))

    def test_insert_returns_new_heap(self):
        heap = MinHeap([Node(3, "c")])
        result = insert(heap, Node(1, "a"))

        self.assertEqual(result.data[0], Node(1, "a"))
        self.assertEqual(len(result.data), 2)
        self.assertEqual(len(heap.data), 1)

    def test_extract_min_returns_smallest_and_new_heap(self):
        heap = insert(insert(MinHeap(), Node(3, "c")), Node(1, "a"))
        new_heap, smallest = extract_min(heap)

        self.assertEqual(smallest, Node(1, "a"))
        self.assertEqual(len(new_heap.data), 1)
        self.assertEqual(heap.data[0], Node(1, "a"))

    def test_count_frequency(self):
        self.assertEqual(count_frequency("aaabbc"), {"a": 3, "b": 2, "c": 1})

    def test_build_tree_and_generate_codes_round_trip(self):
        queue = create_priority_queue(count_frequency("aaabbc"))
        root = build_tree_from_queue(queue)
        codes = generate_codes(root)
        encoded = encode("aaabbc", codes)

        self.assertEqual(decode(encoded, root), "aaabbc")
        self.assertEqual(root.freq, 6)

    def test_huffman_encoding_empty_string(self):
        encoded, decoded, codes = huffman_encoding("")

        self.assertEqual(encoded, "")
        self.assertEqual(decoded, "")
        self.assertEqual(codes, {})

    def test_huffman_encoding_single_repeated_character(self):
        encoded, decoded, codes = huffman_encoding("aaaa")

        self.assertEqual(encoded, "0000")
        self.assertEqual(decoded, "aaaa")
        self.assertEqual(codes, {"a": "0"})


if __name__ == "__main__":
    unittest.main()
