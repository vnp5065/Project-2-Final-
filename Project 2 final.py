from flask import Flask, render_template, request

app = Flask(__name__)

# -------------------------------
# Modified Dijkstra Algorithm
# -------------------------------
def dijkstra(graph, start, end):
    nodes = graph["nodes"]
    edges = graph["edges"]

    distances = {node: float('inf') for node in nodes}
    risks = {node: float('inf') for node in nodes}
    previous = {node: None for node in nodes}

    distances[start] = 0
    risks[start] = 0

    queue = [(0, 0, start)]  # (cost, risk, node)

    while queue:
        queue.sort()
        current_cost, current_risk, current_node = queue.pop(0)

        for edge in edges:
            if edge["from"] == current_node:

                new_cost = current_cost + edge["distance"] + edge["risk"]
                new_risk = current_risk + edge["risk"]

                if (new_cost < distances[edge["to"]] or
                   (new_cost == distances[edge["to"]] and new_risk < risks[edge["to"]])):

                    distances[edge["to"]] = new_cost
                    risks[edge["to"]] = new_risk
                    previous[edge["to"]] = current_node
                    queue.append((new_cost, new_risk, edge["to"]))

    path = []
    curr = end
    while curr:
        path.insert(0, curr)
        curr = previous[curr]

    return path, distances[end]


# -------------------------------
# Step-by-step explanation
# -------------------------------
def explain_path(graph, path):
    edges = graph["edges"]

    steps = []
    total = 0

    for i in range(len(path) - 1):
        a = path[i]
        b = path[i + 1]

        for edge in edges:
            if edge["from"] == a and edge["to"] == b:
                cost = edge["distance"] + edge["risk"]
                total += cost

                steps.append({
                    "from": a,
                    "to": b,
                    "distance": edge["distance"],
                    "risk": edge["risk"],
                    "cost": cost
                })

    return steps, total


# -------------------------------
# ROUTE
# -------------------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    path = None
    cost = None
    steps = None

    if request.method == 'POST':

        graph = {
            "nodes": ["A", "B", "C", "D"],
            "edges": [
                {"from": "A", "to": "B", "distance": 5, "risk": 2},
                {"from": "A", "to": "C", "distance": 3, "risk": 5},
                {"from": "B", "to": "D", "distance": 4, "risk": 1},
                {"from": "C", "to": "D", "distance": 2, "risk": 2}
            ]
        }

        path, cost = dijkstra(graph, "A", "D")
        steps, total = explain_path(graph, path)

    return render_template('index.html', path=path, cost=cost, steps=steps)


# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)