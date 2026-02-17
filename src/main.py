from data.graphs import cities_adjacency, cities_weights, cities_a_star
from src.uninformed import UninformedSearch
from src.informed import InformedSearch

# Test Uninformed (Figure 1)
un_search = UninformedSearch(cities_adjacency)
print("BFS Path:", un_search.bfs("Addis Ababa", "Axum"))

# Test Informed (Figure 3)
inf_search = InformedSearch(cities_a_star)
print("A* Path:", inf_search.a_star("Addis Ababa", "Moyale"))