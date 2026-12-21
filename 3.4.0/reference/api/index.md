# dependenpy

Dependenpy package.

Show the inter-dependencies between modules of Python packages.

With dependenpy you will be able to analyze the internal dependencies in your Python code, i.e. which module needs which other module. You will then be able to build a dependency matrix and use it for other purposes.

If you read this message, you probably want to learn about the library and not the command-line tool: please refer to the README.md included in this package to get the link to the official documentation.

Modules:

- **`cli`** –

  Deprecated. Import from `dependenpy` directly.
- **`debug`** –

  Deprecated. Import from `dependenpy` directly.
- **`dsm`** –

  Deprecated. Import from `dependenpy` directly.
- **`finder`** –

  Deprecated. Import from `dependenpy` directly.
- **`helpers`** –

  Deprecated. Import from `dependenpy` directly.
- **`node`** –

  Deprecated. Import from `dependenpy` directly.
- **`plugins`** –

  Deprecated. Import from `dependenpy` directly.
- **`structures`** –

  Deprecated. Import from `dependenpy` directly.

Classes:

- **`DSM`** –

  Deprecated and renamed `Scan`.
- **`Dependency`** –

  Dependency class.
- **`Edge`** –

  Edge class. Used in Graph class.
- **`Finder`** –

  Main package finder class.
- **`Graph`** –

  Graph class.
- **`InstalledPackageFinder`** –

  Finder to find installed Python packages using importlib.
- **`InternalDependencies`** –

  Dependenpy provider for Archan.
- **`LeafNode`** –

  Shared code between Package and Module.
- **`LocalPackageFinder`** –

  Finder to find local packages (directories on the disk).
- **`Matrix`** –

  Store a square grid of dependency counts for a list of nodes.
- **`Module`** –

  Module class.
- **`NodeMixin`** –

  Shared code between Scan, Package and Module.
- **`Package`** –

  Package class.
- **`PackageFinder`** –

  Abstract package finder class.
- **`PackageSpec`** –

  Holder for a package specification (given as argument to Scan).
- **`PrintMixin`** –

  Print mixin class.
- **`RootNode`** –

  Shared code between Scan and Package.
- **`Scan`** –

  Scan Python packages and modules for dependencies.
- **`TreeMap`** –

  TreeMap class.
- **`Vertex`** –

  Vertex class. Used in Graph class.

Functions:

- **`get_parser`** –

  Return the CLI argument parser.
- **`guess_depth`** –

  Guess the optimal depth to use for the given list of arguments.
- **`main`** –

  Run the main program.

Attributes:

- **`CSV`** –

  CSV format.
- **`FORMAT`** –

  Supported output formats.
- **`JSON`** –

  JSON format.
- **`TEXT`** –

  Plain text format.

## CSV

```
CSV = 'csv'
```

CSV format.

## FORMAT

```
FORMAT = (CSV, JSON, TEXT)
```

Supported output formats.

## JSON

```
JSON = 'json'
```

JSON format.

## TEXT

```
TEXT = 'text'
```

Plain text format.

## DSM

```
DSM(
    *packages: str,
    build_tree: bool = True,
    build_dependencies: bool = True,
    enforce_init: bool = True,
)
```

Bases: `Scan`

Deprecated and renamed `Scan`.

Parameters:

- ### **`*packages`**

  (`str`, default: `()` ) –

  List of packages to search for.
- ### **`build_tree`**

  (`bool`, default: `True` ) –

  Auto-build the tree or not.
- ### **`build_dependencies`**

  (`bool`, default: `True` ) –

  Auto-build the dependencies or not.
- ### **`enforce_init`**

  (`bool`, default: `True` ) –

  If True, only treat directories if they contain an `__init__.py` file.

Methods:

- **`__bool__`** –

  Node as Boolean.
- **`__contains__`** –

  Get result of \_contains, cache it and return it.
- **`__getitem__`** –

  Return the corresponding Package or Module object.
- **`as_dict`** –

  Return the dependencies as a dictionary.
- **`as_graph`** –

  Create a graph with self as node, cache it, return it.
- **`as_matrix`** –

  Create a matrix with self as node, cache it, return it.
- **`as_treemap`** –

  Return the dependencies as a TreeMap.
- **`build_dependencies`** –

  Recursively build the dependencies for sub-modules and sub-packages.
- **`build_tree`** –

  Build the Python packages tree.
- **`get`** –

  Get item through `__getitem__` and cache the result.
- **`get_target`** –

  Get the result of \_get\_target, cache it and return it.
- **`print`** –

  Print the object in a file or on standard output by default.
- **`print_graph`** –

  Print the graph for self's nodes.
- **`print_matrix`** –

  Print the matrix for self's nodes.
- **`print_treemap`** –

  Print the matrix for self's nodes.

Attributes:

- **`base_packages`** (`tuple[str, ...]`) –

  Packages initially specified.
- **`empty`** (`bool`) –

  Whether the node has neither modules nor packages.
- **`enforce_init`** (`bool`) –

  Whether to enforce the presence of `__init__.py` files.
- **`finder`** (`Finder`) –

  Finder instance for locating packages and modules.
- **`is_scan`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`isdsm`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`ismodule`** (`bool`) –

  Property to check if object is instance of Module.
- **`ispackage`** (`bool`) –

  Property to check if object is instance of Package.
- **`modules`** (`list[Module]`) –

  List of modules contained in the node.
- **`not_found`** (`list[str]`) –

  List of packages that were not found.
- **`packages`** (`list[Package]`) –

  List of packages contained in the node.
- **`specs`** (`list[PackageSpec]`) –

  List of package specifications found.
- **`submodules`** (`list[Module]`) –

  Property to return all sub-modules of the node, recursively.

### base\_packages

```
base_packages: tuple[str, ...] = packages
```

Packages initially specified.

### empty

```
empty: bool
```

Whether the node has neither modules nor packages.

Returns:

- `bool` –

  True if empty, False otherwise.

### enforce\_init

```
enforce_init: bool = enforce_init
```

Whether to enforce the presence of `__init__.py` files.

### finder

```
finder: Finder = Finder()
```

Finder instance for locating packages and modules.

### is\_scan

```
is_scan: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a Scan.

### isdsm

```
isdsm: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a Scan.

### ismodule

```
ismodule: bool
```

Property to check if object is instance of Module.

Returns:

- `bool` –

  Whether this object is a module.

### ispackage

```
ispackage: bool
```

Property to check if object is instance of Package.

Returns:

- `bool` –

  Whether this object is a package.

### modules

```
modules: list[Module] = []
```

List of modules contained in the node.

### not\_found

```
not_found: list[str] = []
```

List of packages that were not found.

### packages

```
packages: list[Package] = []
```

List of packages contained in the node.

### specs

```
specs: list[PackageSpec] = PackageSpec.combine(specs)
```

List of package specifications found.

### submodules

```
submodules: list[Module]
```

Property to return all sub-modules of the node, recursively.

Returns:

- `list[Module]` –

  The sub-modules.

### \_\_bool\_\_

```
__bool__() -> bool
```

Node as Boolean.

Returns:

- `bool` –

  Result of node.empty.

### \_\_contains\_\_

```
__contains__(item: Package | Module) -> bool
```

Get result of \_contains, cache it and return it.

Parameters:

- #### **`item`**

  (`Package | Module`) –

  A package or module.

Returns:

- `bool` –

  True if self contains item, False otherwise.

### \_\_getitem\_\_

```
__getitem__(item: str) -> Package | Module
```

Return the corresponding Package or Module object.

Parameters:

- #### **`item`**

  (`str`) –

  Name of the package/module, dot-separated.

Raises:

- `KeyError` –

  When the package or module cannot be found.

Returns:

- `Package | Module` –

  The corresponding object.

### as\_dict

```
as_dict() -> dict
```

Return the dependencies as a dictionary.

Returns:

- `dict` –

  Dictionary of dependencies.

### as\_graph

```
as_graph(depth: int = 0) -> Graph
```

Create a graph with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.

Returns:

- `Graph` –

  An instance of Graph.

### as\_matrix

```
as_matrix(depth: int = 0) -> Matrix
```

Create a matrix with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.

Returns:

- `Matrix` –

  An instance of Matrix.

### as\_treemap

```
as_treemap() -> TreeMap
```

Return the dependencies as a TreeMap.

Returns:

- `TreeMap` –

  An instance of TreeMap.

### build\_dependencies

```
build_dependencies() -> None
```

Recursively build the dependencies for sub-modules and sub-packages.

Iterate on node's modules then packages and call their build\_dependencies methods.

### build\_tree

```
build_tree() -> None
```

Build the Python packages tree.

### get

```
get(item: str) -> Package | Module
```

Get item through `__getitem__` and cache the result.

Parameters:

- #### **`item`**

  (`str`) –

  Name of package or module.

Returns:

- `Package | Module` –

  The corresponding object.

### get\_target

```
get_target(target: str) -> Package | Module
```

Get the result of \_get\_target, cache it and return it.

Parameters:

- #### **`target`**

  (`str`) –

  Target to find.

Returns:

- `Package | Module` –

  Package containing target or corresponding module.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

### print\_graph

```
print_graph(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the graph for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `graph.print`.

### print\_matrix

```
print_matrix(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `matrix.print`.

### print\_treemap

```
print_treemap(
    format: str | None = None,
    output: IO = stdout,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `treemap.print`.

## Dependency

```
Dependency(
    source: Module,
    lineno: int,
    target: str | Module | Package,
    what: str | None = None,
)
```

Dependency class.

Represent a dependency from a module to another.

Parameters:

- ### **`source`**

  (`Module`) –

  Source Module.
- ### **`lineno`**

  (`int`) –

  Number of line at which import statement occurs.
- ### **`target`**

  (`str | Module | Package`) –

  The target node.
- ### **`what`**

  (`str | None`, default: `None` ) –

  What is imported (optional).

Attributes:

- **`external`** (`bool`) –

  Property to tell if the dependency's target is a valid node.
- **`lineno`** –

  Line number of the import statement.
- **`source`** –

  Source module.
- **`target`** –

  Target module or package.
- **`what`** –

  What is imported (optional).

### external

```
external: bool
```

Property to tell if the dependency's target is a valid node.

Returns:

- `bool` –

  Whether the dependency's target is a valid node.

### lineno

```
lineno = lineno
```

Line number of the import statement.

### source

```
source = source
```

Source module.

### target

```
target = target
```

Target module or package.

### what

```
what = what
```

What is imported (optional).

## Edge

```
Edge(
    vertex_out: Vertex, vertex_in: Vertex, weight: int = 1
)
```

Edge class. Used in Graph class.

Parameters:

- ### **`vertex_out`**

  (`Vertex`) –

  source vertex (edge going out).
- ### **`vertex_in`**

  (`Vertex`) –

  target vertex (edge going in).
- ### **`weight`**

  (`int`, default: `1` ) –

  weight of the edge.

Methods:

- **`go_from`** –

  Tell the edge to go out from this vertex.
- **`go_in`** –

  Tell the edge to go into this vertex.

Attributes:

- **`vertex_in`** (`Vertex | None`) –

  Incoming vertex.
- **`vertex_out`** (`Vertex | None`) –

  Outgoing vertex.
- **`weight`** –

  Weight of the edge.

### vertex\_in

```
vertex_in: Vertex | None = None
```

Incoming vertex.

### vertex\_out

```
vertex_out: Vertex | None = None
```

Outgoing vertex.

### weight

```
weight = weight
```

Weight of the edge.

### go\_from

```
go_from(vertex: Vertex) -> None
```

Tell the edge to go out from this vertex.

Parameters:

- #### **`vertex`**

  (`Vertex`) –

  vertex to go from.

### go\_in

```
go_in(vertex: Vertex) -> None
```

Tell the edge to go into this vertex.

Parameters:

- #### **`vertex`**

  (`Vertex`) –

  vertex to go into.

## Finder

```
Finder(finders: list[type] | None = None)
```

Main package finder class.

Initialize it with a list of package finder classes (not instances).

Parameters:

- ### **`finders`**

  (`list[type] | None`, default: `None` ) –

  list of package finder classes (not instances) in a specific order. Default: \[LocalPackageFinder, InstalledPackageFinder\].

Methods:

- **`find`** –

  Find a package using package finders.

Attributes:

- **`finders`** (`list[PackageFinder]`) –

  Selected finders.

### finders

```
finders: list[PackageFinder] = finder_instances
```

Selected finders.

### find

```
find(package: str, **kwargs: Any) -> PackageSpec | None
```

Find a package using package finders.

Return the first package found.

Parameters:

- #### **`package`**

  (`str`) –

  package to find.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  additional keyword arguments used by finders.

Returns:

- `PackageSpec | None` –

  Package spec or None.

## Graph

```
Graph(*nodes: Scan | Package | Module, depth: int = 0)
```

Bases: `PrintMixin`

Graph class.

A class to build a graph given a list of nodes. After instantiation, it has two attributes: vertices, the set of nodes, and edges, the set of edges.

An intermediary matrix is built to ease the creation of the graph.

Parameters:

- ### **`*nodes`**

  (`list of Scan/Package/Module`, default: `()` ) –

  the nodes on which to build the graph.
- ### **`depth`**

  (`int`, default: `0` ) –

  the depth of the intermediary matrix. See the documentation for Matrix class.

Methods:

- **`print`** –

  Print the object in a file or on standard output by default.

Attributes:

- **`edges`** –

  Set of edges in the graph.
- **`vertices`** –

  Set of vertices in the graph.

### edges

```
edges = set()
```

Set of edges in the graph.

### vertices

```
vertices = set(vertices)
```

Set of vertices in the graph.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

## InstalledPackageFinder

Bases: `PackageFinder`

Finder to find installed Python packages using importlib.

Methods:

- **`find`** –

  Find method.

### find

```
find(package: str, **kwargs: Any) -> PackageSpec | None
```

Find method.

Parameters:

- #### **`package`**

  (`str`) –

  package to find.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  additional keyword arguments.

Returns:

- `PackageSpec | None` –

  Package spec or None.

## InternalDependencies

Bases: `Provider`

Dependenpy provider for Archan.

Methods:

- **`get_data`** –

  Provide matrix data for internal dependencies in a set of packages.

Attributes:

- **`argument_list`** –

  List of arguments for the provider.
- **`description`** –

  Description of the provider.
- **`identifier`** –

  Identifier of the provider.
- **`name`** –

  Name of the provider.

### argument\_list

```
argument_list = (
    archan.Argument(
        "packages",
        list,
        "The list of packages to check for.",
    ),
    archan.Argument(
        "enforce_init",
        bool,
        default=True,
        description="Whether to assert presence of __init__.py files in directories.",
    ),
    archan.Argument(
        "depth", int, "The depth of the matrix to generate."
    ),
)
```

List of arguments for the provider.

### description

```
description = "Provide matrix data about internal dependencies in a set of packages."
```

Description of the provider.

### identifier

```
identifier = 'dependenpy.InternalDependencies'
```

Identifier of the provider.

### name

```
name = 'Internal Dependencies'
```

Name of the provider.

### get\_data

```
get_data(
    packages: list[str],
    enforce_init: bool = True,
    depth: int | None = None,
) -> DesignStructureMatrix
```

Provide matrix data for internal dependencies in a set of packages.

Parameters:

- #### **`packages`**

  (`list[str]`) –

  The list of packages to check for.
- #### **`enforce_init`**

  (`bool`, default: `True` ) –

  Whether to assert presence of **init**.py files in directories.
- #### **`depth`**

  (`int | None`, default: `None` ) –

  The depth of the matrix to generate.

Returns:

- `DesignStructureMatrix` –

  A dependency matrix for archan.

## LeafNode

```
LeafNode()
```

Shared code between Package and Module.

Methods:

- **`absolute_name`** –

  Return the absolute name of the node.

Attributes:

- **`depth`** (`int`) –

  Property to tell the depth of the node in the tree.
- **`root`** (`Package`) –

  Property to return the root of this node.

### depth

```
depth: int
```

Property to tell the depth of the node in the tree.

Returns:

- `int` –

  The node's depth in the tree.

### root

```
root: Package
```

Property to return the root of this node.

Returns:

- **`Package`** ( `Package` ) –

  this node's root package.

### absolute\_name

```
absolute_name(depth: int = 0) -> str
```

Return the absolute name of the node.

Concatenate names from root to self within depth.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Maximum depth to go to.

Returns:

- `str` –

  Absolute name of the node (until given depth is reached).

## LocalPackageFinder

Bases: `PackageFinder`

Finder to find local packages (directories on the disk).

Methods:

- **`find`** –

  Find method.

### find

```
find(package: str, **kwargs: Any) -> PackageSpec | None
```

Find method.

Parameters:

- #### **`package`**

  (`str`) –

  Package to find.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments.

Returns:

- `PackageSpec | None` –

  Package spec or None.

## Matrix

```
Matrix(*nodes: Scan | Package | Module, depth: int = 0)
```

Bases: `PrintMixin`

Store a square grid of dependency counts for a list of nodes.

The `keys` attribute lists the module or package names for both axes. Each cell in `data` counts dependencies from its row to its column.

Parameters:

- ### **`*nodes`**

  (`Scan | Package | Module`, default: `()` ) –

  The nodes on which to build the matrix.
- ### **`depth`**

  (`int`, default: `0` ) –

  The depth of the matrix. This depth is always absolute, meaning that building a matrix with a sub-package "A.B.C" and a depth of 1 will return a matrix of size 1, containing A only. To see the matrix for the sub-modules and sub-packages in C, you will have to give depth=4.

Methods:

- **`cast`** –

  Cast a set of keys and an array to a Matrix object.
- **`print`** –

  Print the object in a file or on standard output by default.

Attributes:

- **`data`** –

  The data of the matrix.
- **`keys`** –

  The keys of the matrix.
- **`size`** –

  The size of the matrix.
- **`total`** (`int`) –

  Return the total number of dependencies within this matrix.

### data

```
data = data
```

The data of the matrix.

### keys

```
keys = [key.absolute_name() for key in keys]
```

The keys of the matrix.

### size

```
size = size
```

The size of the matrix.

### total

```
total: int
```

Return the total number of dependencies within this matrix.

Returns:

- `int` –

  The total number of dependencies.

### cast

```
cast(keys: list[str], data: list[list[int]]) -> Matrix
```

Cast a set of keys and an array to a Matrix object.

Parameters:

- #### **`keys`**

  (`list[str]`) –

  The matrix keys.
- #### **`data`**

  (`list[list[int]]`) –

  The matrix data.

Returns:

- `Matrix` –

  A new matrix.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

## Module

```
Module(
    name: str,
    path: str,
    scan: Scan | None = None,
    package: Package | None = None,
    *,
    dsm: Scan | None = _sentinel,
)
```

Bases: `LeafNode`, `NodeMixin`, `PrintMixin`

Module class.

This class represents a Python module (a Python file).

Parameters:

- ### **`name`**

  (`str`) –

  Name of the module.
- ### **`path`**

  (`str`) –

  Path to the module.
- ### **`scan`**

  (`Scan | None`, default: `None` ) –

  Parent scan.
- ### **`package`**

  (`Package | None`, default: `None` ) –

  Parent Package.
- ### **`dsm`**

  (`Scan | None`, default: `_sentinel` ) –

  Deprecated, use `scan`.

Methods:

- **`__contains__`** –

  Whether given item is contained inside this module.
- **`absolute_name`** –

  Return the absolute name of the node.
- **`as_dict`** –

  Return the dependencies as a dictionary.
- **`build_dependencies`** –

  Build the dependencies for this module.
- **`cardinal`** –

  Return the number of dependencies of this module to the given node.
- **`get_imports`** –

  Return all the import statements given an AST body (AST nodes).
- **`parse_code`** –

  Read the source code and return all the import statements.
- **`print`** –

  Print the object in a file or on standard output by default.

Attributes:

- **`RECURSIVE_NODES`** –

  Nodes that can be recursive.
- **`dependencies`** (`list[Dependency]`) –

  List of dependencies.
- **`depth`** (`int`) –

  Property to tell the depth of the node in the tree.
- **`dsm`** (`Scan | None`) –

  Deprecated, use `scan`.
- **`is_scan`** (`bool`) –

  Property to check if object is instance of Scan.
- **`isdsm`** (`bool`) –

  Property to check if object is instance of Scan.
- **`ismodule`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`ispackage`** (`bool`) –

  Property to check if object is instance of Package.
- **`name`** –

  Name of the module.
- **`package`** –

  Package to which the module belongs.
- **`path`** –

  Path to the module.
- **`root`** (`Package`) –

  Property to return the root of this node.
- **`scan`** –

  Parent Scan.

### RECURSIVE\_NODES

```
RECURSIVE_NODES = (
    ast.ClassDef,
    ast.FunctionDef,
    ast.If,
    ast.IfExp,
    ast.Try,
    ast.With,
    ast.ExceptHandler,
)
```

Nodes that can be recursive.

### dependencies

```
dependencies: list[Dependency] = []
```

List of dependencies.

### depth

```
depth: int
```

Property to tell the depth of the node in the tree.

Returns:

- `int` –

  The node's depth in the tree.

### dsm

```
dsm: Scan | None
```

Deprecated, use `scan`.

### is\_scan

```
is_scan: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### isdsm

```
isdsm: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### ismodule

```
ismodule: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a module.

### ispackage

```
ispackage: bool
```

Property to check if object is instance of Package.

Returns:

- `bool` –

  Whether this object is a package.

### name

```
name = name
```

Name of the module.

### package

```
package = package
```

Package to which the module belongs.

### path

```
path = path
```

Path to the module.

### root

```
root: Package
```

Property to return the root of this node.

Returns:

- **`Package`** ( `Package` ) –

  this node's root package.

### scan

```
scan = scan
```

Parent Scan.

### \_\_contains\_\_

```
__contains__(item: Package | Module) -> bool
```

Whether given item is contained inside this module.

Parameters:

- #### **`item`**

  (`Package / Module`) –

  a package or module.

Returns:

- `bool` –

  True if self is item or item is self's package and self if an `__init__` module.

### absolute\_name

```
absolute_name(depth: int = 0) -> str
```

Return the absolute name of the node.

Concatenate names from root to self within depth.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Maximum depth to go to.

Returns:

- `str` –

  Absolute name of the node (until given depth is reached).

### as\_dict

```
as_dict(absolute: bool = False) -> dict
```

Return the dependencies as a dictionary.

Parameters:

- #### **`absolute`**

  (`bool`, default: `False` ) –

  Whether to use the absolute name.

Returns:

- `dict` –

  Dictionary of dependencies.

### build\_dependencies

```
build_dependencies() -> None
```

Build the dependencies for this module.

Parse the code with ast, find all the import statements, convert them into Dependency objects.

### cardinal

```
cardinal(to: Package | Module) -> int
```

Return the number of dependencies of this module to the given node.

Parameters:

- #### **`to`**

  (`Package | Module`) –

  The target node.

Returns:

- `int` –

  Number of dependencies.

### get\_imports

```
get_imports(ast_body: Sequence[AST]) -> list[dict]
```

Return all the import statements given an AST body (AST nodes).

Parameters:

- #### **`ast_body`**

  (`Sequence[AST]`) –

  The body to filter.

Returns:

- `list[dict]` –

  The import statements.

### parse\_code

```
parse_code() -> list[dict]
```

Read the source code and return all the import statements.

Returns:

- `list[dict]` –

  The import statements.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

## NodeMixin

Shared code between Scan, Package and Module.

Attributes:

- **`is_scan`** (`bool`) –

  Property to check if object is instance of Scan.
- **`isdsm`** (`bool`) –

  Property to check if object is instance of Scan.
- **`ismodule`** (`bool`) –

  Property to check if object is instance of Module.
- **`ispackage`** (`bool`) –

  Property to check if object is instance of Package.

### is\_scan

```
is_scan: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### isdsm

```
isdsm: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### ismodule

```
ismodule: bool
```

Property to check if object is instance of Module.

Returns:

- `bool` –

  Whether this object is a module.

### ispackage

```
ispackage: bool
```

Property to check if object is instance of Package.

Returns:

- `bool` –

  Whether this object is a package.

## Package

```
Package(
    name: str,
    path: str,
    scan: Scan | None = None,
    package: Package | None = None,
    limit_to: list[str] | None = None,
    build_tree: bool = True,
    build_dependencies: bool = True,
    enforce_init: bool = True,
    *,
    dsm: Scan | None = _sentinel,
)
```

Bases: `RootNode`, `LeafNode`, `NodeMixin`, `PrintMixin`

Package class.

This class represent Python packages as nodes in a tree.

Parameters:

- ### **`name`**

  (`str`) –

  Name of the package.
- ### **`path`**

  (`str`) –

  Path to the package.
- ### **`scan`**

  (`Scan | None`, default: `None` ) –

  Parent scan.
- ### **`package`**

  (`Package | None`, default: `None` ) –

  Parent package.
- ### **`limit_to`**

  (`list[str] | None`, default: `None` ) –

  List of string to limit the recursive tree-building to what is specified.
- ### **`build_tree`**

  (`bool`, default: `True` ) –

  Auto-build the tree or not.
- ### **`build_dependencies`**

  (`bool`, default: `True` ) –

  Auto-build the dependencies or not.
- ### **`enforce_init`**

  (`bool`, default: `True` ) –

  If True, only treat directories if they contain an `__init__.py` file.
- ### **`dsm`**

  (`Scan | None`, default: `_sentinel` ) –

  Deprecated, use `scan`.

Methods:

- **`__bool__`** –

  Node as Boolean.
- **`__contains__`** –

  Get result of \_contains, cache it and return it.
- **`__getitem__`** –

  Return the corresponding Package or Module object.
- **`absolute_name`** –

  Return the absolute name of the node.
- **`as_dict`** –

  Return the dependencies as a dictionary.
- **`as_graph`** –

  Create a graph with self as node, cache it, return it.
- **`as_matrix`** –

  Create a matrix with self as node, cache it, return it.
- **`as_treemap`** –

  Return the dependencies as a TreeMap.
- **`build_dependencies`** –

  Recursively build the dependencies for sub-modules and sub-packages.
- **`build_tree`** –

  Build the tree for this package.
- **`cardinal`** –

  Return the number of dependencies of this package to the given node.
- **`get`** –

  Get item through `__getitem__` and cache the result.
- **`get_target`** –

  Get the result of \_get\_target, cache it and return it.
- **`print`** –

  Print the object in a file or on standard output by default.
- **`print_graph`** –

  Print the graph for self's nodes.
- **`print_matrix`** –

  Print the matrix for self's nodes.
- **`print_treemap`** –

  Print the matrix for self's nodes.
- **`split_limits_heads`** –

  Return first parts of dot-separated strings, and rest of strings.

Attributes:

- **`depth`** (`int`) –

  Property to tell the depth of the node in the tree.
- **`dsm`** (`Scan | None`) –

  Deprecated, use `scan`.
- **`empty`** (`bool`) –

  Whether the node has neither modules nor packages.
- **`enforce_init`** –

  Whether to enforce the presence of `__init__.py` files.
- **`is_scan`** (`bool`) –

  Property to check if object is instance of Scan.
- **`isdsm`** (`bool`) –

  Property to check if object is instance of Scan.
- **`ismodule`** (`bool`) –

  Property to check if object is instance of Module.
- **`ispackage`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`isroot`** (`bool`) –

  Property to tell if this node is a root node.
- **`issubpackage`** (`bool`) –

  Property to tell if this node is a sub-package.
- **`limit_to`** –

  List of strings to limit the recursive tree-building.
- **`modules`** (`list[Module]`) –

  List of modules contained in the node.
- **`name`** –

  Name of the package.
- **`package`** –

  Parent package.
- **`packages`** (`list[Package]`) –

  List of packages contained in the node.
- **`path`** –

  Path to the package.
- **`root`** (`Package`) –

  Property to return the root of this node.
- **`scan`** –

  Parent Scan.
- **`submodules`** (`list[Module]`) –

  Property to return all sub-modules of the node, recursively.

### depth

```
depth: int
```

Property to tell the depth of the node in the tree.

Returns:

- `int` –

  The node's depth in the tree.

### dsm

```
dsm: Scan | None
```

Deprecated, use `scan`.

### empty

```
empty: bool
```

Whether the node has neither modules nor packages.

Returns:

- `bool` –

  True if empty, False otherwise.

### enforce\_init

```
enforce_init = enforce_init
```

Whether to enforce the presence of `__init__.py` files.

### is\_scan

```
is_scan: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### isdsm

```
isdsm: bool
```

Property to check if object is instance of Scan.

Returns:

- `bool` –

  Whether this object is a Scan.

### ismodule

```
ismodule: bool
```

Property to check if object is instance of Module.

Returns:

- `bool` –

  Whether this object is a module.

### ispackage

```
ispackage: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a package.

### isroot

```
isroot: bool
```

Property to tell if this node is a root node.

Returns:

- `bool` –

  This package has no parent.

### issubpackage

```
issubpackage: bool
```

Property to tell if this node is a sub-package.

Returns:

- `bool` –

  This package has a parent.

### limit\_to

```
limit_to = limit_to or []
```

List of strings to limit the recursive tree-building.

### modules

```
modules: list[Module] = []
```

List of modules contained in the node.

### name

```
name = name
```

Name of the package.

### package

```
package = package
```

Parent package.

### packages

```
packages: list[Package] = []
```

List of packages contained in the node.

### path

```
path = path
```

Path to the package.

### root

```
root: Package
```

Property to return the root of this node.

Returns:

- **`Package`** ( `Package` ) –

  this node's root package.

### scan

```
scan = scan
```

Parent Scan.

### submodules

```
submodules: list[Module]
```

Property to return all sub-modules of the node, recursively.

Returns:

- `list[Module]` –

  The sub-modules.

### \_\_bool\_\_

```
__bool__() -> bool
```

Node as Boolean.

Returns:

- `bool` –

  Result of node.empty.

### \_\_contains\_\_

```
__contains__(item: Package | Module) -> bool
```

Get result of \_contains, cache it and return it.

Parameters:

- #### **`item`**

  (`Package | Module`) –

  A package or module.

Returns:

- `bool` –

  True if self contains item, False otherwise.

### \_\_getitem\_\_

```
__getitem__(item: str) -> Package | Module
```

Return the corresponding Package or Module object.

Parameters:

- #### **`item`**

  (`str`) –

  Name of the package/module, dot-separated.

Raises:

- `KeyError` –

  When the package or module cannot be found.

Returns:

- `Package | Module` –

  The corresponding object.

### absolute\_name

```
absolute_name(depth: int = 0) -> str
```

Return the absolute name of the node.

Concatenate names from root to self within depth.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Maximum depth to go to.

Returns:

- `str` –

  Absolute name of the node (until given depth is reached).

### as\_dict

```
as_dict() -> dict
```

Return the dependencies as a dictionary.

Returns:

- `dict` –

  Dictionary of dependencies.

### as\_graph

```
as_graph(depth: int = 0) -> Graph
```

Create a graph with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.

Returns:

- `Graph` –

  An instance of Graph.

### as\_matrix

```
as_matrix(depth: int = 0) -> Matrix
```

Create a matrix with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.

Returns:

- `Matrix` –

  An instance of Matrix.

### as\_treemap

```
as_treemap() -> TreeMap
```

Return the dependencies as a TreeMap.

Returns:

- `TreeMap` –

  An instance of TreeMap.

### build\_dependencies

```
build_dependencies() -> None
```

Recursively build the dependencies for sub-modules and sub-packages.

Iterate on node's modules then packages and call their build\_dependencies methods.

### build\_tree

```
build_tree() -> None
```

Build the tree for this package.

### cardinal

```
cardinal(to: Package | Module) -> int
```

Return the number of dependencies of this package to the given node.

Parameters:

- #### **`to`**

  (`Package | Module`) –

  Target node.

Returns:

- `int` –

  Number of dependencies.

### get

```
get(item: str) -> Package | Module
```

Get item through `__getitem__` and cache the result.

Parameters:

- #### **`item`**

  (`str`) –

  Name of package or module.

Returns:

- `Package | Module` –

  The corresponding object.

### get\_target

```
get_target(target: str) -> Package | Module
```

Get the result of \_get\_target, cache it and return it.

Parameters:

- #### **`target`**

  (`str`) –

  Target to find.

Returns:

- `Package | Module` –

  Package containing target or corresponding module.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

### print\_graph

```
print_graph(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the graph for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `graph.print`.

### print\_matrix

```
print_matrix(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `matrix.print`.

### print\_treemap

```
print_treemap(
    format: str | None = None,
    output: IO = stdout,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `treemap.print`.

### split\_limits\_heads

```
split_limits_heads() -> tuple[list[str], list[str]]
```

Return first parts of dot-separated strings, and rest of strings.

Returns:

- `tuple[list[str], list[str]]` –

  The heads and rest of the strings.

## PackageFinder

Abstract package finder class.

Methods:

- **`find`** –

  Find method.

### find

```
find(package: str, **kwargs: Any) -> PackageSpec | None
```

Find method.

Parameters:

- #### **`package`**

  (`str`) –

  Package to find.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments.

Returns:

- `PackageSpec | None` –

  Package spec or None.

## PackageSpec

```
PackageSpec(
    name: str, path: str, limit_to: list[str] | None = None
)
```

Holder for a package specification (given as argument to Scan).

Parameters:

- ### **`name`**

  (`str`) –

  Name of the package.
- ### **`path`**

  (`str`) –

  Path to the package.
- ### **`limit_to`**

  (`list[str] | None`, default: `None` ) –

  Limitations.

Methods:

- **`__hash__`** –

  Hash method.
- **`add`** –

  Add limitations of given spec to self's.
- **`combine`** –

  Combine package specifications' limitations.

Attributes:

- **`ismodule`** (`bool`) –

  Property to tell if the package is in fact a module (a file).
- **`limit_to`** –

  List of limitations.
- **`name`** –

  Name of the package.
- **`path`** –

  Path to the package.

### ismodule

```
ismodule: bool
```

Property to tell if the package is in fact a module (a file).

Returns:

- `bool` –

  Whether this package is in fact a module.

### limit\_to

```
limit_to = limit_to or []
```

List of limitations.

### name

```
name = name
```

Name of the package.

### path

```
path = path
```

Path to the package.

### \_\_hash\_\_

```
__hash__()
```

Hash method.

The hash is computed based on the package name and path.

### add

```
add(spec: PackageSpec) -> None
```

Add limitations of given spec to self's.

Parameters:

- #### **`spec`**

  (`PackageSpec`) –

  Another spec.

### combine

```
combine(specs: list[PackageSpec]) -> list[PackageSpec]
```

Combine package specifications' limitations.

Parameters:

- #### **`specs`**

  (`list[PackageSpec]`) –

  The package specifications.

Returns:

- `list[PackageSpec]` –

  The new, merged list of PackageSpec.

## PrintMixin

Print mixin class.

Methods:

- **`print`** –

  Print the object in a file or on standard output by default.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

## RootNode

```
RootNode(build_tree: bool = True)
```

Shared code between Scan and Package.

Parameters:

- ### **`build_tree`**

  (`bool`, default: `True` ) –

  Whether to immediately build the tree or not.

Methods:

- **`__bool__`** –

  Node as Boolean.
- **`__contains__`** –

  Get result of \_contains, cache it and return it.
- **`__getitem__`** –

  Return the corresponding Package or Module object.
- **`as_dict`** –

  Return the dependencies as a dictionary.
- **`as_graph`** –

  Create a graph with self as node, cache it, return it.
- **`as_matrix`** –

  Create a matrix with self as node, cache it, return it.
- **`as_treemap`** –

  Return the dependencies as a TreeMap.
- **`build_dependencies`** –

  Recursively build the dependencies for sub-modules and sub-packages.
- **`build_tree`** –

  To be overridden.
- **`get`** –

  Get item through `__getitem__` and cache the result.
- **`get_target`** –

  Get the result of \_get\_target, cache it and return it.
- **`print_graph`** –

  Print the graph for self's nodes.
- **`print_matrix`** –

  Print the matrix for self's nodes.
- **`print_treemap`** –

  Print the matrix for self's nodes.

Attributes:

- **`empty`** (`bool`) –

  Whether the node has neither modules nor packages.
- **`modules`** (`list[Module]`) –

  List of modules contained in the node.
- **`packages`** (`list[Package]`) –

  List of packages contained in the node.
- **`submodules`** (`list[Module]`) –

  Property to return all sub-modules of the node, recursively.

### empty

```
empty: bool
```

Whether the node has neither modules nor packages.

Returns:

- `bool` –

  True if empty, False otherwise.

### modules

```
modules: list[Module] = []
```

List of modules contained in the node.

### packages

```
packages: list[Package] = []
```

List of packages contained in the node.

### submodules

```
submodules: list[Module]
```

Property to return all sub-modules of the node, recursively.

Returns:

- `list[Module]` –

  The sub-modules.

### \_\_bool\_\_

```
__bool__() -> bool
```

Node as Boolean.

Returns:

- `bool` –

  Result of node.empty.

### \_\_contains\_\_

```
__contains__(item: Package | Module) -> bool
```

Get result of \_contains, cache it and return it.

Parameters:

- #### **`item`**

  (`Package | Module`) –

  A package or module.

Returns:

- `bool` –

  True if self contains item, False otherwise.

### \_\_getitem\_\_

```
__getitem__(item: str) -> Package | Module
```

Return the corresponding Package or Module object.

Parameters:

- #### **`item`**

  (`str`) –

  Name of the package/module, dot-separated.

Raises:

- `KeyError` –

  When the package or module cannot be found.

Returns:

- `Package | Module` –

  The corresponding object.

### as\_dict

```
as_dict() -> dict
```

Return the dependencies as a dictionary.

Returns:

- `dict` –

  Dictionary of dependencies.

### as\_graph

```
as_graph(depth: int = 0) -> Graph
```

Create a graph with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.

Returns:

- `Graph` –

  An instance of Graph.

### as\_matrix

```
as_matrix(depth: int = 0) -> Matrix
```

Create a matrix with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.

Returns:

- `Matrix` –

  An instance of Matrix.

### as\_treemap

```
as_treemap() -> TreeMap
```

Return the dependencies as a TreeMap.

Returns:

- `TreeMap` –

  An instance of TreeMap.

### build\_dependencies

```
build_dependencies() -> None
```

Recursively build the dependencies for sub-modules and sub-packages.

Iterate on node's modules then packages and call their build\_dependencies methods.

### build\_tree

```
build_tree() -> None
```

To be overridden.

### get

```
get(item: str) -> Package | Module
```

Get item through `__getitem__` and cache the result.

Parameters:

- #### **`item`**

  (`str`) –

  Name of package or module.

Returns:

- `Package | Module` –

  The corresponding object.

### get\_target

```
get_target(target: str) -> Package | Module
```

Get the result of \_get\_target, cache it and return it.

Parameters:

- #### **`target`**

  (`str`) –

  Target to find.

Returns:

- `Package | Module` –

  Package containing target or corresponding module.

### print\_graph

```
print_graph(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the graph for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `graph.print`.

### print\_matrix

```
print_matrix(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `matrix.print`.

### print\_treemap

```
print_treemap(
    format: str | None = None,
    output: IO = stdout,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `treemap.print`.

## Scan

```
Scan(
    *packages: str,
    build_tree: bool = True,
    build_dependencies: bool = True,
    enforce_init: bool = True,
)
```

Bases: `RootNode`, `NodeMixin`, `PrintMixin`

Scan Python packages and modules for dependencies.

A scan stores the package tree and the dependencies between its modules. Use `as_matrix()` to generate a square grid of dependency counts as `Matrix`. The tree can also be exported as a dictionary, graph or treemap.

Parameters:

- ### **`*packages`**

  (`str`, default: `()` ) –

  List of packages to search for.
- ### **`build_tree`**

  (`bool`, default: `True` ) –

  Auto-build the tree or not.
- ### **`build_dependencies`**

  (`bool`, default: `True` ) –

  Auto-build the dependencies or not.
- ### **`enforce_init`**

  (`bool`, default: `True` ) –

  If True, only treat directories if they contain an `__init__.py` file.

Methods:

- **`__bool__`** –

  Node as Boolean.
- **`__contains__`** –

  Get result of \_contains, cache it and return it.
- **`__getitem__`** –

  Return the corresponding Package or Module object.
- **`as_dict`** –

  Return the dependencies as a dictionary.
- **`as_graph`** –

  Create a graph with self as node, cache it, return it.
- **`as_matrix`** –

  Create a matrix with self as node, cache it, return it.
- **`as_treemap`** –

  Return the dependencies as a TreeMap.
- **`build_dependencies`** –

  Recursively build the dependencies for sub-modules and sub-packages.
- **`build_tree`** –

  Build the Python packages tree.
- **`get`** –

  Get item through `__getitem__` and cache the result.
- **`get_target`** –

  Get the result of \_get\_target, cache it and return it.
- **`print`** –

  Print the object in a file or on standard output by default.
- **`print_graph`** –

  Print the graph for self's nodes.
- **`print_matrix`** –

  Print the matrix for self's nodes.
- **`print_treemap`** –

  Print the matrix for self's nodes.

Attributes:

- **`base_packages`** (`tuple[str, ...]`) –

  Packages initially specified.
- **`empty`** (`bool`) –

  Whether the node has neither modules nor packages.
- **`enforce_init`** (`bool`) –

  Whether to enforce the presence of `__init__.py` files.
- **`finder`** (`Finder`) –

  Finder instance for locating packages and modules.
- **`is_scan`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`isdsm`** (`bool`) –

  Inherited from NodeMixin. Always True.
- **`ismodule`** (`bool`) –

  Property to check if object is instance of Module.
- **`ispackage`** (`bool`) –

  Property to check if object is instance of Package.
- **`modules`** (`list[Module]`) –

  List of modules contained in the node.
- **`not_found`** (`list[str]`) –

  List of packages that were not found.
- **`packages`** (`list[Package]`) –

  List of packages contained in the node.
- **`specs`** (`list[PackageSpec]`) –

  List of package specifications found.
- **`submodules`** (`list[Module]`) –

  Property to return all sub-modules of the node, recursively.

### base\_packages

```
base_packages: tuple[str, ...] = packages
```

Packages initially specified.

### empty

```
empty: bool
```

Whether the node has neither modules nor packages.

Returns:

- `bool` –

  True if empty, False otherwise.

### enforce\_init

```
enforce_init: bool = enforce_init
```

Whether to enforce the presence of `__init__.py` files.

### finder

```
finder: Finder = Finder()
```

Finder instance for locating packages and modules.

### is\_scan

```
is_scan: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a Scan.

### isdsm

```
isdsm: bool
```

Inherited from NodeMixin. Always True.

Returns:

- `bool` –

  Whether this object is a Scan.

### ismodule

```
ismodule: bool
```

Property to check if object is instance of Module.

Returns:

- `bool` –

  Whether this object is a module.

### ispackage

```
ispackage: bool
```

Property to check if object is instance of Package.

Returns:

- `bool` –

  Whether this object is a package.

### modules

```
modules: list[Module] = []
```

List of modules contained in the node.

### not\_found

```
not_found: list[str] = []
```

List of packages that were not found.

### packages

```
packages: list[Package] = []
```

List of packages contained in the node.

### specs

```
specs: list[PackageSpec] = PackageSpec.combine(specs)
```

List of package specifications found.

### submodules

```
submodules: list[Module]
```

Property to return all sub-modules of the node, recursively.

Returns:

- `list[Module]` –

  The sub-modules.

### \_\_bool\_\_

```
__bool__() -> bool
```

Node as Boolean.

Returns:

- `bool` –

  Result of node.empty.

### \_\_contains\_\_

```
__contains__(item: Package | Module) -> bool
```

Get result of \_contains, cache it and return it.

Parameters:

- #### **`item`**

  (`Package | Module`) –

  A package or module.

Returns:

- `bool` –

  True if self contains item, False otherwise.

### \_\_getitem\_\_

```
__getitem__(item: str) -> Package | Module
```

Return the corresponding Package or Module object.

Parameters:

- #### **`item`**

  (`str`) –

  Name of the package/module, dot-separated.

Raises:

- `KeyError` –

  When the package or module cannot be found.

Returns:

- `Package | Module` –

  The corresponding object.

### as\_dict

```
as_dict() -> dict
```

Return the dependencies as a dictionary.

Returns:

- `dict` –

  Dictionary of dependencies.

### as\_graph

```
as_graph(depth: int = 0) -> Graph
```

Create a graph with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.

Returns:

- `Graph` –

  An instance of Graph.

### as\_matrix

```
as_matrix(depth: int = 0) -> Matrix
```

Create a matrix with self as node, cache it, return it.

Parameters:

- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.

Returns:

- `Matrix` –

  An instance of Matrix.

### as\_treemap

```
as_treemap() -> TreeMap
```

Return the dependencies as a TreeMap.

Returns:

- `TreeMap` –

  An instance of TreeMap.

### build\_dependencies

```
build_dependencies() -> None
```

Recursively build the dependencies for sub-modules and sub-packages.

Iterate on node's modules then packages and call their build\_dependencies methods.

### build\_tree

```
build_tree() -> None
```

Build the Python packages tree.

### get

```
get(item: str) -> Package | Module
```

Get item through `__getitem__` and cache the result.

Parameters:

- #### **`item`**

  (`str`) –

  Name of package or module.

Returns:

- `Package | Module` –

  The corresponding object.

### get\_target

```
get_target(target: str) -> Package | Module
```

Get the result of \_get\_target, cache it and return it.

Parameters:

- #### **`target`**

  (`str`) –

  Target to find.

Returns:

- `Package | Module` –

  Package containing target or corresponding module.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

### print\_graph

```
print_graph(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the graph for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the graph.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `graph.print`.

### print\_matrix

```
print_matrix(
    format: str | None = None,
    output: IO = stdout,
    depth: int = 0,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`depth`**

  (`int`, default: `0` ) –

  Depth of the matrix.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `matrix.print`.

### print\_treemap

```
print_treemap(
    format: str | None = None,
    output: IO = stdout,
    **kwargs: Any,
) -> None
```

Print the matrix for self's nodes.

Parameters:

- #### **`format`**

  (`str | None`, default: `None` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  File descriptor on which to write.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional keyword arguments passed to `treemap.print`.

## TreeMap

```
TreeMap(*nodes: Any, value: int = -1)
```

Bases: `PrintMixin`

TreeMap class.

Parameters:

- ### **`*nodes`**

  (`Any`, default: `()` ) –

  the nodes from which to build the treemap.
- ### **`value`**

  (`int`, default: `-1` ) –

  the value of the current area.

Methods:

- **`print`** –

  Print the object in a file or on standard output by default.

Attributes:

- **`value`** –

  The value of the current area.

### value

```
value = value
```

The value of the current area.

### print

```
print(
    format: str | None = TEXT,
    output: IO = stdout,
    *,
    color: bool | None = None,
    **kwargs: Any,
) -> None
```

Print the object in a file or on standard output by default.

Parameters:

- #### **`format`**

  (`str | None`, default: `TEXT` ) –

  Output format (csv, json or text).
- #### **`output`**

  (`IO`, default: `stdout` ) –

  Descriptor to an opened file (default to standard output).
- #### **`color`**

  (`bool | None`, default: `None` ) –

  Whether to style text matrices. By default, detect terminals and disable styling when the `NO_COLOR` environment variable is nonempty.
- #### **`**kwargs`**

  (`Any`, default: `{}` ) –

  Additional arguments.

## Vertex

```
Vertex(name: str)
```

Vertex class. Used in Graph class.

Parameters:

- ### **`name`**

  (`str`) –

  name of the vertex.

Methods:

- **`connect_from`** –

  Connect another vertex to this one.
- **`connect_to`** –

  Connect this vertex to another one.

Attributes:

- **`edges_in`** (`set[Edge]`) –

  Incoming edges.
- **`edges_out`** (`set[Edge]`) –

  Outgoing edges.
- **`name`** –

  Name of the vertex.

### edges\_in

```
edges_in: set[Edge] = set()
```

Incoming edges.

### edges\_out

```
edges_out: set[Edge] = set()
```

Outgoing edges.

### name

```
name = name
```

Name of the vertex.

### connect\_from

```
connect_from(vertex: Vertex, weight: int = 1) -> Edge
```

Connect another vertex to this one.

Parameters:

- #### **`vertex`**

  (`Vertex`) –

  Vertex to connect from.
- #### **`weight`**

  (`int`, default: `1` ) –

  Weight of the edge.

Returns:

- `Edge` –

  The newly created edge.

### connect\_to

```
connect_to(vertex: Vertex, weight: int = 1) -> Edge
```

Connect this vertex to another one.

Parameters:

- #### **`vertex`**

  (`Vertex`) –

  Vertex to connect to.
- #### **`weight`**

  (`int`, default: `1` ) –

  Weight of the edge.

Returns:

- `Edge` –

  The newly created edge.

## get\_parser

```
get_parser() -> ArgumentParser
```

Return the CLI argument parser.

Returns:

- `ArgumentParser` –

  An argparse parser.

## guess\_depth

```
guess_depth(packages: Sequence[str]) -> int
```

Guess the optimal depth to use for the given list of arguments.

Parameters:

- ### **`packages`**

  (`Sequence[str]`) –

  List of packages.

Returns:

- `int` –

  Guessed depth to use.

## main

```
main(args: list[str] | None = None) -> int
```

Run the main program.

This function is executed when you type `dependenpy` or `python -m dependenpy`.

Parameters:

- ### **`args`**

  (`list[str] | None`, default: `None` ) –

  Arguments passed from the command line.

Returns:

- `int` –

  An exit code. 0 (OK), 1 (scan empty) or 2 (error).
