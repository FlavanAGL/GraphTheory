import streamlit as st

experiments = {
    1: {
        "title": "Basic Graph Types",
        "aim": (
            "To implement basic graphs such as null graph, complete graph, cycle graph, "
            "path graph, complete bipartite graph, and wheel graph."
        ),
        "theory": [
            ("Definition", "A **graph** G is defined as an ordered pair G = (V, E), where V is a finite "
             "non-empty set of vertices and E ⊆ V × V is a set of edges."),
            ("Null Graph", r"N_n : |V| = n,\quad E = \emptyset"),
            ("Complete Graph", r"K_n : \text{every pair adjacent} \Rightarrow |E| = \frac{n(n-1)}{2}"),
            ("Cycle Graph", r"C_n : V=\{v_1,\ldots,v_n\},\; E=\{(v_i,v_{i+1})\mid 1\le i<n\}\cup\{(v_n,v_1)\}"),
            ("Path Graph", r"P_n : V=\{v_1,\ldots,v_n\},\; E=\{(v_i,v_{i+1})\mid 1\le i<n\}"),
            ("Complete Bipartite", r"K_{m,n} : V=A\cup B,\;|A|=m,\;|B|=n,\;E=\{(a,b)\mid a\in A,b\in B\} \Rightarrow |E|=mn"),
            ("Wheel Graph", r"W_n : C_{n-1} \text{ plus one hub vertex connected to all rim vertices} \Rightarrow |E|=2(n-1)"),
        ],
    },
    2: {
        "title": "Graph Isomorphism",
        "aim": (
            "To implement graph isomorphism verification in order to compare "
            "structural equivalence between graphs."
        ),
        "theory": [
            ("Definition", "Two graphs G₁ = (V₁, E₁) and G₂ = (V₂, E₂) are **isomorphic** "
             "(written G₁ ≅ G₂) if there exists a bijection f: V₁ → V₂ preserving adjacency."),
            ("Condition", r"(u,v)\in E_1 \iff (f(u),f(v))\in E_2 \quad \forall\; u,v\in V_1"),
            ("Necessary", "Equal vertex count |V₁| = |V₂|, equal edge count |E₁| = |E₂|, "
             "and identical degree sequences. These are necessary but not sufficient."),
        ],
    },
    3: {
        "title": "Subgraph Generation",
        "aim": (
            "To implement generation of various subgraphs: induced subgraph, "
            "spanning subgraph, and edge-deleted subgraph."
        ),
        "theory": [
            ("Definition", "H = (V', E') is a **subgraph** of G = (V, E) if V' ⊆ V and E' ⊆ E."),
            ("Induced Subgraph", r"G[S]:\; V'=S\subseteq V,\quad E'=\{(u,v)\in E\mid u,v\in S\}"),
            ("Spanning Subgraph", r"V'=V \text{ (all vertices retained)},\quad E'\subseteq E"),
            ("Edge-Deleted", r"G - e:\; V'=V,\quad E'=E\setminus\{e\} \text{ for some } e\in E"),
        ],
    },
    4: {
        "title": "Degree Sequence & Graphical Check",
        "aim": (
            "To implement construction of a graph for a given degree sequence, "
            "verifying the sequence is graphical."
        ),
        "theory": [
            ("Definition", "A sequence d₁ ≥ d₂ ≥ ⋯ ≥ dₙ of non-negative integers is **graphical** "
             "if it is the degree sequence of some simple graph."),
            ("Erdős–Gallai", r"\sum_{i=1}^{n} d_i \text{ must be even, and for each } k\in\{1,\ldots,n\}:"),
            ("Inequality", r"\sum_{i=1}^{k} d_i \;\le\; k(k-1) + \sum_{i=k+1}^{n} \min(d_i,\,k)"),
            ("Algorithm", "The Havel–Hakimi algorithm iteratively removes the highest-degree vertex "
             "and reduces neighbors' degrees to reconstruct the graph."),
        ],
    },
    5: {
        "title": "Line Graph Construction",
        "aim": (
            "To convert the original graph into its line graph, where each edge of the original "
            "graph becomes a vertex in the new graph, and adjacency is defined by shared endpoints."
        ),
        "theory": [
            ("Definition", "The **line graph** L(G) of a graph G = (V, E) is defined as:"),
            ("Vertices", r"V(L(G)) = E(G)"),
            ("Adjacency", r"e_1,e_2\in V(L(G)) \text{ adjacent} \iff e_1,e_2 \text{ share a common endpoint in } G"),
            ("Degree", r"\deg_{L(G)}(e)=\deg(u)+\deg(v)-2 \quad \text{for edge } e=(u,v)\in G"),
            ("Whitney", "Whitney's theorem: for connected graphs with ≥ 5 vertices, "
             "L(G₁) ≅ L(G₂) implies G₁ ≅ G₂."),
        ],
    },
    6: {
        "title": "Kruskal's MST Algorithm",
        "aim": (
            "To implement Kruskal's algorithm to generate a Minimum Spanning Tree (MST), "
            "ensuring all vertices are connected with minimum possible total edge weight without cycles."
        ),
        "theory": [
            ("Spanning Tree", "A **spanning tree** T of a connected graph G is a subgraph that "
             "includes all vertices and is acyclic and connected."),
            ("MST", r"\text{MST minimises } \sum_{e\in T} w(e) \text{ over all spanning trees } T"),
            ("Kruskal's Step", r"\text{Sort } E \text{ by weight. For each edge } e=(u,v) \text{ in order:}"),
            ("Union-Find", r"\text{if } \mathrm{find}(u)\neq\mathrm{find}(v) \;\Rightarrow\; \mathrm{union}(u,v),\;\text{add } e \text{ to } T"),
            ("Complexity", r"O(|E|\log|E|) \text{ time using Union-Find with path compression}"),
        ],
    },
    7: {
        "title": "Shortest Path Algorithm",
        "aim": (
            "To implement a shortest path algorithm to compute the shortest path "
            "between vertices in a weighted graph."
        ),
        "theory": [
            ("Definition", "**Dijkstra's algorithm** computes single-source shortest paths in a "
             "weighted graph with non-negative edge weights."),
            ("Relaxation", r"d[v] = \min_{u} \bigl(d[u] + w(u,v)\bigr)"),
            ("Complexity", r"O\bigl((|V|+|E|)\log|V|\bigr) \text{ with a min-priority queue}"),
            ("Bellman-Ford", r"O(|V|\cdot|E|) \text{ for graphs with negative weights; detects negative cycles}"),
            ("Floyd-Warshall", r"O(|V|^3) \text{ for all-pairs shortest paths}"),
        ],
    },
    8: {
        "title": "Walks, Trails and Paths",
        "aim": (
            "To implement the generation of closed walks, trails, and paths "
            "in a connected graph."
        ),
        "theory": [
            ("Walk", "A **walk** W is a sequence v₀, e₁, v₁, …, eₖ, vₖ where each eᵢ = (vᵢ₋₁, vᵢ) ∈ E. "
             "Vertices and edges may repeat."),
            ("Trail", r"\text{Trail: a walk with no repeated edge (vertices may repeat)}"),
            ("Path", r"\text{Path: a walk with no repeated vertex (implies no repeated edge)}"),
            ("Closed Walk", r"\text{Closed walk: } v_0 = v_k;\quad \text{Circuit: closed trail (no repeated edge)}"),
            ("Length", "The length of a walk is the number of edges traversed."),
        ],
    },
    9: {
        "title": "Eulerian Circuit",
        "aim": (
            "To implement an algorithm that checks existence of an Eulerian circuit and "
            "constructs a circuit that traverses every edge of the graph exactly once."
        ),
        "theory": [
            ("Definition", "An **Eulerian circuit** is a closed trail visiting every edge of G exactly once."),
            ("Euler's Theorem", r"\text{G has an Eulerian circuit} \iff G \text{ is connected and } \deg(v)\equiv 0\pmod{2}\;\forall\; v\in V"),
            ("Eulerian Path", r"\text{Eulerian path exists} \iff \text{exactly two vertices have odd degree}"),
            ("Hierholzer", r"O(|E|) \text{ construction by iteratively splicing cycles from unvisited edges}"),
        ],
    },
    10: {
        "title": "Hamiltonian Circuit",
        "aim": (
            "To implement a method that determines whether a graph contains a Hamiltonian circuit — "
            "a cycle that visits every vertex exactly once except the starting vertex."
        ),
        "theory": [
            ("Definition", "A **Hamiltonian circuit** visits each vertex v ∈ V exactly once "
             "and returns to the starting vertex."),
            ("Dirac's Condition", r"|V|\ge 3 \text{ and } \deg(v)\ge\frac{|V|}{2}\;\forall\;v \;\Rightarrow\; G \text{ is Hamiltonian}"),
            ("Ore's Condition", r"\deg(u)+\deg(v)\ge|V| \text{ for every non-adjacent pair } u,v \;\Rightarrow\; G \text{ is Hamiltonian}"),
            ("Complexity", "Determining existence is **NP-complete** in general. "
             "Backtracking with pruning is used for exact solutions."),
        ],
    },
    11: {
        "title": "Graph Coloring",
        "aim": (
            "To implement a graph coloring algorithm that assigns colors to vertices such that "
            "no two adjacent vertices share the same color, using the minimum chromatic number."
        ),
        "theory": [
            ("Definition", "A **proper vertex coloring** is a function c: V → {1,…,k} such that "
             "c(u) ≠ c(v) for every edge (u,v) ∈ E."),
            ("Chromatic Number", r"\chi(G) = \min\{k \mid G \text{ is } k\text{-colorable}\}"),
            ("Clique Bound", r"\chi(G) \ge \omega(G) \quad (\omega(G)=\text{clique number of } G)"),
            ("Brook's Theorem", r"\chi(G) \le \Delta(G)+1;\quad \chi(G)\le\Delta(G) \text{ unless } G=K_n \text{ or an odd cycle}"),
            ("Greedy", r"O(|V|+|E|) \text{ greedy coloring; may not achieve } \chi(G). \text{ Finding }\chi(G)\text{ is NP-hard.}"),
        ],
    },
}


def render_theory_page():
    st.markdown("""
    <style>
    .theory-header {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 6px;
    }
    .theory-sub {
        color: #94a3b8;
        font-size: 16px;
        margin-bottom: 28px;
    }
    .aim-box {
        background: rgba(56, 189, 248, 0.07);
        border-left: 3px solid #38bdf8;
        border-radius: 0 12px 12px 0;
        padding: 14px 18px;
        color: #e2e8f0;
        font-size: 15px;
        line-height: 1.7;
        margin-bottom: 18px;
    }
    .def-label {
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #818cf8;
        margin-bottom: 4px;
        margin-top: 12px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="theory-header">📐 Aims & Theory</div>', unsafe_allow_html=True)
    st.markdown('<div class="theory-sub">Mathematical definitions and aims for all 11 experiments</div>',
                unsafe_allow_html=True)

    search = st.text_input("🔍 Search experiments", placeholder="Type experiment number or keyword...")

    for num, exp in experiments.items():
        title = exp["title"]
        if search:
            q = search.lower()
            if not (q in str(num) or q in title.lower() or q in exp["aim"].lower()):
                continue

        with st.expander(f"**Expt {num}** — {title}", expanded=False):

            st.markdown('<div class="def-label">Aim</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="aim-box">{exp["aim"]}</div>', unsafe_allow_html=True)

            st.markdown('<div class="def-label">Theory</div>', unsafe_allow_html=True)

            for label, content in exp["theory"]:
                is_latex = content.startswith("\\") or (
                    any(c in content for c in [r"\frac", r"\sum", r"\Rightarrow", r"\iff",
                                               r"\le", r"\ge", r"\cdot", r"\mid", r"\quad",
                                               r"\pmod", r"\forall", r"\in", r"\subseteq",
                                               r"\cup", r"\cap", r"\setminus", r"\omega",
                                               r"\Delta", r"\alpha", r"\beta", r"\chi",
                                               r"_{", r"^{", r"\text", r"\mathrm"])
                )

                st.markdown(f"**{label}**")
                if is_latex:
                    st.latex(content)
                else:
                    st.markdown(content)

                st.markdown("")


# ---------------------------------------------------
# STANDALONE RUN
# ---------------------------------------------------

if __name__ == "__main__":
    st.set_page_config(
        page_title="Graph Theory — Aims & Theory",
        page_icon="📐",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    st.markdown("""
    <style>
    .stApp { background: linear-gradient(to bottom right, #0f172a, #020617); color: white; }
    section[data-testid="stSidebar"] { background: #020617; border-right: 1px solid #1e293b; }
    h1,h2,h3 { color: white !important; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.05);
        border: 1px solid #334155;
        border-radius: 12px;
        color: white;
    }
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        border-radius: 14px !important;
        color: white !important;
        font-size: 15px !important;
    }
    .streamlit-expanderContent {
        background: rgba(255,255,255,0.02) !important;
        border: 1px solid rgba(255,255,255,0.06) !important;
        border-radius: 0 0 14px 14px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    render_theory_page()