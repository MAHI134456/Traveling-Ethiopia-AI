# src/adversarial.py

class MiniMaxSearch:
    def __init__(self, tree):
        self.tree = tree

    def solve(self):
        root = self.tree["Addis Ababa"]
        best_val = float('-inf')
        best_move = None

        # Level 1: Agent (Max) chooses between Ambo, Butajira, Adama
        for move, branch in root.items():
            val = self.adversary_turn(branch)
            if val > best_val:
                best_val = val
                best_move = move
        return best_move, best_val

    def adversary_turn(self, node):
        # Level 2: Adversary (Min) chooses between sub-cities (e.g., Mojo, Dire Dawa)
        if isinstance(node, list): 
            return min(node) # If direct leaves, Min picks worst
        
        v = float('inf')
        for sub_city in node.values():
            v = min(v, self.agent_turn(sub_city))
        return v

    def agent_turn(self, node):
        # Level 3: Agent (Max) picks the best coffee from the final options
        if isinstance(node, list):
            return max(node) # Agent picks best quality (e.g., 9 from [7, 9])
        
        v = float('-inf')
        for option in node.values():
            v = max(v, self.adversary_turn(option))
        return v