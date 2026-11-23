# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2020, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

from __future__ import annotations

import copy
import json
from typing import TYPE_CHECKING, Any

from colorama import Fore, Style

from dependenpy._internal.helpers import PrintMixin

if TYPE_CHECKING:
    from dependenpy._internal.scan import Module, Package, Scan


class Matrix(PrintMixin):
    """Store a square grid of dependency counts for a list of nodes.

    The `keys` attribute lists the module or package names for both axes.
    Each cell in `data` counts dependencies from its row to its column.
    """

    def __init__(self, *nodes: Scan | Package | Module, depth: int = 0):
        """Initialization method.

        Parameters:
            *nodes: The nodes on which to build the matrix.
            depth: The depth of the matrix. This depth is always
                absolute, meaning that building a matrix with a sub-package
                "A.B.C" and a depth of 1 will return a matrix of size 1,
                containing A only. To see the matrix for the sub-modules and
                sub-packages in C, you will have to give depth=4.
        """
        modules: list[Module] = []
        for node in nodes:
            if node.ismodule:
                modules.append(node)  # ty:ignore[invalid-argument-type]
            elif node.ispackage or node.is_scan:
                modules.extend(node.submodules)  # ty:ignore[missing-union-attribute]

        if depth < 1:
            keys = modules
        else:
            keys = []
            for module in modules:
                if module.depth <= depth:
                    keys.append(module)
                    continue
                package = module.package
                while package.depth > depth and package.package and package not in nodes:  # ty:ignore[missing-union-attribute]
                    package = package.package  # ty:ignore[missing-union-attribute]
                if package not in keys:
                    keys.append(package)

        size = len(keys)
        data = [[0] * size for _ in range(size)]
        keys = sorted(keys, key=lambda key: key.absolute_name())  # ty:ignore[missing-union-attribute]

        if depth < 1:
            for index, key in enumerate(keys):
                key.index = index  # ty:ignore[invalid-assignment]
            for index, key in enumerate(keys):
                for dep in key.dependencies:  # ty:ignore[missing-union-attribute]
                    if dep.external:
                        continue
                    if dep.target.ismodule and dep.target in keys:  # ty:ignore[missing-union-attribute]
                        data[index][dep.target.index] += 1  # ty:ignore[missing-attribute]
                    elif dep.target.ispackage:  # ty:ignore[missing-union-attribute]
                        init = dep.target.get("__init__")  # ty:ignore[missing-union-attribute]
                        if init is not None and init in keys:
                            data[index][init.index] += 1  # ty:ignore[missing-attribute]
        else:
            for row, row_key in enumerate(keys):
                for col, col_key in enumerate(keys):
                    data[row][col] = row_key.cardinal(to=col_key)  # ty:ignore[invalid-argument-type,missing-union-attribute]

        self.size = size
        """The size of the matrix."""
        self.keys = [key.absolute_name() for key in keys]  # ty:ignore[missing-union-attribute]
        """The keys of the matrix."""
        self.data = data
        """The data of the matrix."""

    @staticmethod
    def cast(keys: list[str], data: list[list[int]]) -> Matrix:
        """Cast a set of keys and an array to a Matrix object.

        Arguments:
            keys: The matrix keys.
            data: The matrix data.

        Returns:
            A new matrix.
        """
        matrix = Matrix()
        matrix.keys = copy.deepcopy(keys)
        matrix.data = copy.deepcopy(data)
        return matrix

    @property
    def total(self) -> int:
        """Return the total number of dependencies within this matrix.

        Returns:
            The total number of dependencies.
        """
        return sum(cell for line in self.data for cell in line)

    def _to_csv(self, **kwargs: Any) -> str:  # noqa: ARG002
        text = ["module,", ",".join(self.keys)]
        for index, key in enumerate(self.keys):
            line = ",".join(map(str, self.data[index]))
            text.append(f"{key},{line}")
        return "\n".join(text)

    def _to_json(self, **kwargs: Any) -> str:
        return json.dumps({"keys": self.keys, "data": self.data}, **kwargs)

    def _to_text(self, **kwargs: Any) -> str:
        if not self.keys or not self.data:
            return ""
        zero = kwargs.pop("zero", "0")
        color = kwargs.pop("color", True)
        max_key_length = max(len(key) for key in [*self.keys, "Module"])
        max_dep_length = max([len(str(col)) for line in self.data for col in line] + [len(zero)])
        key_col_length = len(str(len(self.keys)))
        key_line_length = max(key_col_length, 2)
        column_length = max(key_col_length, max_dep_length)
        bold = Style.BRIGHT if color else ""
        reset = Style.RESET_ALL if color else ""
        colors = (Fore.CYAN, Fore.GREEN, Fore.YELLOW, Fore.RED)
        if color:
            # Zero cells stay unstyled and do not affect the scale for positive counts.
            values = [value for line in self.data for value in line if value > 0]
            min_deps = min(values, default=0)
            dep_range = max(max(values, default=0) - min_deps, 1)

        # first line left headers
        text = [f"\n {bold}{'Module':>{max_key_length}}{reset} │ {bold}{'Id':>{key_line_length}}{reset} │"]
        # first line column headers
        for index, _ in enumerate(self.keys):
            text.append(f"{bold}{index:^{column_length}}{reset}│")
        text.append("\n")
        # line of dashes
        text.append(f" {'─' * max_key_length}─┼─{'─' * key_line_length}─┼")
        for _ in range(len(self.keys) - 1):
            text.append(f"{'─' * column_length}┼")  # noqa: PERF401
        text.append(f"{'─' * column_length}┤")
        text.append("\n")
        # lines
        for index, key in enumerate(self.keys):
            text.append(f" {key:>{max_key_length}} │ {bold}{index:>{key_line_length}}{reset} │")
            for value in self.data[index]:
                cell = f"{value or zero:>{column_length}}"
                if color and value > 0:
                    cell_color = colors[(value - min_deps) * (len(colors) - 1) // dep_range]
                    cell = f"{cell_color}{cell}{reset}"
                text.append(f"{cell}│")
            text.append("\n")
        text.append("\n")

        return "".join(text)


class TreeMap(PrintMixin):
    """TreeMap class."""

    def __init__(self, *nodes: Any, value: int = -1):  # noqa: ARG002
        """Initialization method.

        Arguments:
            *nodes: the nodes from which to build the treemap.
            value: the value of the current area.
        """
        # if nodes:
        #     matrix_lower_level = Matrix(*nodes, depth=2)
        #     matrix_current_level = Matrix(*nodes, depth=1)
        #     if value == -1:
        #         value = sum(c for row in matrix_current_level.data for c in row)
        #     splits = [0]
        #     key_comp = matrix_lower_level.keys[0].split('.')[0]
        #     i = 1
        #     for key in matrix_lower_level.keys[1:]:
        #         key = key.split('.')[0]
        #         if key != key_comp:
        #             splits.append(i)
        #             key_comp = key
        #         i += 1
        #     splits.append(i)
        #
        #     self.data = []
        #     for i in range(len(splits) - 1):
        #         self.data.append([])
        #         rows = matrix_lower_level.data[splits[i]:splits[i+1]]
        #         for j in range(len(splits) - 1):
        #             self.data[i].append([row[splits[j]:splits[j+1]] for row in rows])

        self.value = value
        """The value of the current area."""

    def _to_csv(self, **kwargs: Any) -> str:  # noqa: ARG002
        return ""

    def _to_json(self, **kwargs: Any) -> str:  # noqa: ARG002
        return ""

    def _to_text(self, **kwargs: Any) -> str:  # noqa: ARG002
        return ""


class Vertex:
    """Vertex class. Used in Graph class."""

    def __init__(self, name: str) -> None:
        """Initialization method.

        Parameters:
            name (str): name of the vertex.
        """
        self.name = name
        """Name of the vertex."""
        self.edges_in: set[Edge] = set()
        """Incoming edges."""
        self.edges_out: set[Edge] = set()
        """Outgoing edges."""

    def __str__(self):
        return self.name

    def connect_to(self, vertex: Vertex, weight: int = 1) -> Edge:
        """Connect this vertex to another one.

        Parameters:
            vertex: Vertex to connect to.
            weight: Weight of the edge.

        Returns:
            The newly created edge.
        """
        for edge in self.edges_out:
            if vertex == edge.vertex_in:
                return edge
        return Edge(self, vertex, weight)

    def connect_from(self, vertex: Vertex, weight: int = 1) -> Edge:
        """Connect another vertex to this one.

        Parameters:
            vertex: Vertex to connect from.
            weight: Weight of the edge.

        Returns:
            The newly created edge.
        """
        for edge in self.edges_in:
            if vertex == edge.vertex_out:
                return edge
        return Edge(vertex, self, weight)


class Edge:
    """Edge class. Used in Graph class."""

    def __init__(self, vertex_out: Vertex, vertex_in: Vertex, weight: int = 1) -> None:
        """Initialization method.

        Parameters:
            vertex_out (Vertex): source vertex (edge going out).
            vertex_in (Vertex): target vertex (edge going in).
            weight (int): weight of the edge.
        """
        self.vertex_out: Vertex | None = None
        """Outgoing vertex."""
        self.vertex_in: Vertex | None = None
        """Incoming vertex."""
        self.weight = weight
        """Weight of the edge."""
        self.go_from(vertex_out)
        self.go_in(vertex_in)

    def __str__(self):
        return f"{self.vertex_out.name} --{self.weight}--> {self.vertex_in.name}"  # ty:ignore[missing-union-attribute]

    def go_from(self, vertex: Vertex) -> None:
        """Tell the edge to go out from this vertex.

        Parameters:
            vertex (Vertex): vertex to go from.
        """
        if self.vertex_out:
            self.vertex_out.edges_out.remove(self)
        self.vertex_out = vertex
        vertex.edges_out.add(self)

    def go_in(self, vertex: Vertex) -> None:
        """Tell the edge to go into this vertex.

        Parameters:
            vertex (Vertex): vertex to go into.
        """
        if self.vertex_in:
            self.vertex_in.edges_in.remove(self)
        self.vertex_in = vertex
        vertex.edges_in.add(self)


class Graph(PrintMixin):
    """Graph class.

    A class to build a graph given a list of nodes. After instantiation,
    it has two attributes: vertices, the set of nodes,
    and edges, the set of edges.
    """

    def __init__(self, *nodes: Scan | Package | Module, depth: int = 0) -> None:
        """Initialization method.

        An intermediary matrix is built to ease the creation of the graph.

        Parameters:
            *nodes (list of Scan/Package/Module):
                the nodes on which to build the graph.
            depth (int): the depth of the intermediary matrix. See
                the documentation for Matrix class.
        """
        self.edges = set()
        """Set of edges in the graph."""
        vertices = []
        matrix = Matrix(*nodes, depth=depth)
        for key in matrix.keys:
            vertices.append(Vertex(key))  # noqa: PERF401
        for line_index, line in enumerate(matrix.data):
            for col_index, cell in enumerate(line):
                if cell > 0:
                    self.edges.add(Edge(vertices[line_index], vertices[col_index], weight=cell))
        self.vertices = set(vertices)
        """Set of vertices in the graph."""

    def _to_csv(self, **kwargs: Any) -> str:
        header = kwargs.pop("header", True)
        text = ["vertex_out,edge_weight,vertex_in\n" if header else ""]
        for edge in self.edges:
            text.append(f"{edge.vertex_out.name},{edge.weight},{edge.vertex_in.name}\n")  # ty:ignore[missing-union-attribute]  # noqa: PERF401
        for vertex in self.vertices:
            if not (vertex.edges_out or vertex.edges_in):
                text.append("{vertex.name},,\n")  # noqa: PERF401
        return "".join(text)

    def _to_json(self, **kwargs: Any) -> str:
        return json.dumps(
            {
                "vertices": [vertex.name for vertex in self.vertices],
                "edges": [
                    {"out": edge.vertex_out.name, "weight": edge.weight, "in": edge.vertex_in.name}  # ty:ignore[missing-union-attribute]
                    for edge in self.edges
                ],
            },
            **kwargs,
        )

    def _to_text(self, **kwargs: Any) -> str:  # noqa: ARG002
        return ""
