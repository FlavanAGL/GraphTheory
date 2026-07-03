import networkx as nx
import matplotlib.pyplot as plt

def solve_sudoku_coloring(G, fixed_map):
    print("\n--- Coloring Trace for 4x4 Sudoku Graph ---")

    color_dict = fixed_map.copy()

    color_names = {
        0: 'Red (1)',
        1: 'Blue (2)',
        2: 'Green (3)',
        3: 'Yellow (4)'
    }

    for node, c_id in color_dict.items():
        print(f"Vertex {node} -> FIXED CLUE assigned {color_names[c_id]}")

    nodes_to_color = [n for n in sorted(G.nodes()) if n not in fixed_map]

    def backtrack(index):
        if index == len(nodes_to_color):
            return True

        node = nodes_to_color[index]

        used_colors = {
            color_dict[nbr]
            for nbr in G.neighbors(node)
            if nbr in color_dict
        }

        for color in range(4):
            if color not in used_colors:
                color_dict[node] = color

                if backtrack(index + 1):
                    return True

                del color_dict[node]

        return False

    backtrack(0)

    for node in sorted(G.nodes()):
        if node not in fixed_map:
            assigned = color_names.get(
                color_dict.get(node, -1),
                'UNSOLVABLE'
            )
            print(f"Vertex {node} -> assigned {assigned}")

    chromatic_num = max(color_dict.values()) + 1
    print(f">> Chromatic Number achieved: {chromatic_num}")

    return color_dict


def main():

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.suptitle(
        "Sudoku Solved using Graph Coloring",
        fontsize=16,
        fontweight='bold'
    )

    G_sudoku = nx.Graph()

    row_straight = []
    row_curved = []

    col_straight = []
    col_curved = []

    block_edges = []

    # Create vertices
    for r in range(4):
        for c in range(4):
            G_sudoku.add_node((r, c))

    # Create edges
    for r1 in range(4):
        for c1 in range(4):
            for r2 in range(4):
                for c2 in range(4):

                    if (r1, c1) < (r2, c2):

                        # Same row
                        if r1 == r2:
                            if abs(c1 - c2) == 1:
                                row_straight.append(((r1, c1), (r2, c2)))
                            else:
                                row_curved.append(((r1, c1), (r2, c2)))

                        # Same column
                        elif c1 == c2:
                            if abs(r1 - r2) == 1:
                                col_straight.append(((r1, c1), (r2, c2)))
                            else:
                                col_curved.append(((r1, c1), (r2, c2)))

                        # Same 2x2 block
                        elif (r1 // 2 == r2 // 2) and (c1 // 2 == c2 // 2):
                            block_edges.append(((r1, c1), (r2, c2)))

    G_sudoku.add_edges_from(
        row_straight +
        row_curved +
        col_straight +
        col_curved +
        block_edges
    )

    pos_sudoku = {
        (r, c): (c, -r)
        for r in range(4)
        for c in range(4)
    }

    # ==================================================
    # Initial Sudoku
    #
    # 0 0 0 3
    # 3 0 0 0
    # 0 3 0 0
    # 0 0 0 0
    # ==================================================

    sudoku = [
        [0, 0, 0, 3],
        [3, 0, 0, 0],
        [0, 3, 0, 0],
        [0, 0, 0, 0]
    ]

    fixed_clues = {}

    for r in range(4):
        for c in range(4):
            if sudoku[r][c] != 0:
                fixed_clues[(r, c)] = sudoku[r][c] - 1

    cdict_sudoku = solve_sudoku_coloring(
        G_sudoku,
        fixed_clues
    )

    palette_sudoku = [
        '#FF6666',
        '#66B2FF',
        '#66FF66',
        '#FFFF66'
    ]

    num_map_sudoku = {
        0: '1',
        1: '2',
        2: '3',
        3: '4'
    }

    colors_sudoku = [
        palette_sudoku[cdict_sudoku[node]]
        for node in G_sudoku.nodes()
    ]

    labels_sudoku = {
        node: num_map_sudoku[cdict_sudoku[node]]
        for node in G_sudoku.nodes()
    }

    ax.set_title(
        "4x4 Sudoku Graph",
        fontsize=12,
        fontweight='bold'
    )

    # Straight row edges
    nx.draw_networkx_edges(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        edgelist=row_straight,
        edge_color='crimson',
        width=1.5,
        alpha=0.7
    )

    # Straight column edges
    nx.draw_networkx_edges(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        edgelist=col_straight,
        edge_color='seagreen',
        width=1.5,
        alpha=0.7
    )

    # Block edges
    nx.draw_networkx_edges(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        edgelist=block_edges,
        edge_color='dodgerblue',
        width=1.5,
        alpha=0.8
    )

    G_directed = nx.DiGraph(G_sudoku)

    # Curved row edges
    for u, v in row_curved:
        rad = 0.4 if u[0] < 2 else -0.4

        nx.draw_networkx_edges(
            G_directed,
            pos_sudoku,
            ax=ax,
            edgelist=[(u, v)],
            edge_color='crimson',
            width=1.5,
            alpha=0.8,
            connectionstyle=f"arc3,rad={rad}",
            arrows=True,
            arrowstyle='-'
        )

    # Curved column edges
    for u, v in col_curved:
        rad = -0.4 if u[1] < 2 else 0.4

        nx.draw_networkx_edges(
            G_directed,
            pos_sudoku,
            ax=ax,
            edgelist=[(u, v)],
            edge_color='seagreen',
            width=1.5,
            alpha=0.8,
            connectionstyle=f"arc3,rad={rad}",
            arrows=True,
            arrowstyle='-'
        )

    nx.draw_networkx_nodes(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        node_color=colors_sudoku,
        node_size=1000,
        edgecolors='black',
        linewidths=1.5
    )

    nx.draw_networkx_labels(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        labels=labels_sudoku,
        font_color='black',
        font_weight='bold',
        font_size=15
    )

    # Highlight fixed clues
    clue_nodes = list(fixed_clues.keys())
    clue_colors = [
        palette_sudoku[fixed_clues[node]]
        for node in clue_nodes
    ]

    nx.draw_networkx_nodes(
        G_sudoku,
        pos_sudoku,
        ax=ax,
        nodelist=clue_nodes,
        node_color=clue_colors,
        node_size=1000,
        edgecolors='black',
        linewidths=3.5
    )

    ax.axis('off')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()