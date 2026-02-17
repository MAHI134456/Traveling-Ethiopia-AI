# test_logic.py
from data.graph import cities_adjacency, cities_weights, cities_a_star
from src.uninformed import UninformedSearch
from src.informed import InformedSearch
from data.graph import coffee_decision_tree
from src.adversarial import MiniMaxSearch

def test_all_searches():
    start = "Addis Ababa"
    goal = "Axum"

    print("--- STARTING SEARCH VALIDATION: ADDIS ABABA TO AXUM ---")

    # 1. Test BFS (Uninformed)
    un_search = UninformedSearch(cities_adjacency)
    bfs_path = un_search.bfs(start, goal)
    print(f"\n[Figure 1] BFS Path: {' -> '.join(bfs_path) if bfs_path else 'No Path'}")

    # 2. Test DFS (Uninformed)
    dfs_path = un_search.dfs(start, goal)
    print(f"[Figure 1] DFS Path: {' -> '.join(dfs_path) if dfs_path else 'No Path'}")

    # 3. Test UCS (Informed)
    inf_search = InformedSearch(cities_weights)
    ucs_path, ucs_cost = inf_search.ucs(start, goal)
    print(f"\n[Figure 2] UCS Path: {' -> '.join(ucs_path)}")
    print(f"Total Cost (g): {ucs_cost}")

    # 4. Test A* (Informed)
    # Note: We use the A* data which contains heuristics
    astar_search = InformedSearch(cities_a_star)
    as_path, as_cost = astar_search.a_star(start, goal)
    print(f"\n[Figure 3] A* Path: {' -> '.join(as_path)}")
    print(f"Total Cost (g): {as_cost}")


   


def test_adversarial():
    print("\n--- STARTING ADVERSARIAL VALIDATION: COFFEE QUALITY ---")
    adversary = MiniMaxSearch(coffee_decision_tree)
    best_move, utility = adversary.solve()
    print(f"[Figure 4] MiniMax Choice: {best_move}")
    print(f"Guaranteed Coffee Quality: {utility}")



if __name__ == "__main__":
    test_all_searches()
    test_adversarial()