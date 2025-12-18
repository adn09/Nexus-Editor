from collections import defaultdict

# create a Directed Acyclic graph ,our main task is to accomplish the autocomplete feature for this we are going to add vertices in the graph that are keyword of different langauge , if the keyword is present in two languages join the vertices and then we will traverse the graph to get the autocomplete feature
# Directed Acyclic Graph (DAG) is one of the options. by using DAG you can merge all similar subpath to only one. as a result much of space will be reserved

# DAG is a directed graph that has no cycles connecting the edges. It means that it is impossible to traverse the entire graph starting from one edge. DAG is used in many applications such as task scheduling, data compression, and many more
# traverse through all nodes in the graph and find the common prefix between two words
# then we will merge the two words into one word and delete the other word from the graph
# we will repeat this process until we traverse through all the nodes in the graph.

# we will use the following classes to implement the DAG
# 1.DAGNode: This class represents a node in the DAG. It has two properties: value and children. The value property stores the character of the node. The children property stores the children of the node.
# 2.DAG: This class represents the DAG. It has one property: root. The root property stores the root node of the DAG. It has two methods: insert and get_subpath. The insert method inserts a keyword into the DAG. The get_subpath method returns the subpath of the DAG that starts with the given prefix.

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word
    #write the get word function
    def get_words(self, node:TrieNode, prefix=""):
        if node is None:
            node = self.root
        #return one word
        words = []
        for char in node.children:
            if char == "*":
                words.append(prefix)
            else:
                words.extend(self.get_words(node.children[char], prefix + char))
        return words
    def is_getWord(self,prefix=""):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
    def get_subpath(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None  # Prefix not found in the trie
            node = node.children[char]
        return node
    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
    def get_words_with_prefix(self, prefix):
        node = self.get_subpath(prefix)
        if node is None:
            return []
        return self.get_words(node, prefix[:-1])

def main():
    words = ["hello", "helloworld", "hi", "hey", "help", "heroku", "hellow", "how", "how to use", "hers","if","this","else"]
    autocomplete_trie = Trie()

    for word in words:
        autocomplete_trie.insert(word)

    prefix = "h"
    print("Words with prefix %s:" % prefix)
    print(autocomplete_trie.get_words_with_prefix(prefix))


if __name__ == "__main__":
    main()




