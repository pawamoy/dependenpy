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

# dependenpy scan module.
#
# This is the core module of dependenpy. It contains the following classes:
#
# - [`Scan`][dependenpy.Scan]: scans packages and modules for dependencies,
# - [`Package`][dependenpy.Package]: represents a Python package,
# - [`Module`][dependenpy.Module]: represents a Python module,
# - [`Dependency`][dependenpy.Dependency]: represents a dependency between two modules.

from __future__ import annotations

import ast
import json
import sys
from os import listdir
from os.path import isdir, isfile, join, splitext
from pathlib import Path
from typing import TYPE_CHECKING, Any
from warnings import warn

from dependenpy._internal.finder import Finder, PackageSpec
from dependenpy._internal.helpers import PrintMixin
from dependenpy._internal.node import LeafNode, NodeMixin, RootNode

if TYPE_CHECKING:
    from collections.abc import Sequence


_sentinel = object()


class Scan(RootNode, NodeMixin, PrintMixin):
    """Scan Python packages and modules for dependencies.

    A scan stores the package tree and the dependencies between its modules.
    Use `as_matrix()` to generate a square grid of dependency counts as `Matrix`.
    The tree can also be exported as a dictionary, graph or treemap.
    """

    def __init__(
        self,
        *packages: str,
        build_tree: bool = True,
        build_dependencies: bool = True,
        enforce_init: bool = True,
    ):
        """Initialization method.

        Parameters:
            *packages: List of packages to search for.
            build_tree: Auto-build the tree or not.
            build_dependencies: Auto-build the dependencies or not.
            enforce_init: If True, only treat directories if they contain an `__init__.py` file.
        """
        self.base_packages: tuple[str, ...] = packages
        """Packages initially specified."""
        self.finder: Finder = Finder()
        """Finder instance for locating packages and modules."""
        self.specs: list[PackageSpec] = []
        """List of package specifications found."""
        self.not_found: list[str] = []
        """List of packages that were not found."""
        self.enforce_init: bool = enforce_init
        """Whether to enforce the presence of `__init__.py` files."""

        specs = []
        for package in packages:
            spec = self.finder.find(package, enforce_init=enforce_init)
            if spec:
                specs.append(spec)
            else:
                self.not_found.append(package)

        if not specs:
            print("** dependenpy: Scan empty.", file=sys.stderr)  # noqa: T201

        self.specs = PackageSpec.combine(specs)

        for module in self.not_found:
            print(f"** dependenpy: Not found: {module}.", file=sys.stderr)  # noqa: T201

        super().__init__(build_tree)

        if build_tree and build_dependencies:
            self.build_dependencies()

    def __str__(self):
        packages_names = ", ".join([package.name for package in self.packages])
        return f"Dependency scan for packages: [{packages_names}]"

    @property
    def is_scan(self) -> bool:
        """Inherited from NodeMixin. Always True.

        Returns:
            Whether this object is a Scan.
        """
        return True

    # YORE: Bump 4: Remove block.
    @property
    def isdsm(self) -> bool:
        """Inherited from NodeMixin. Always True.

        Returns:
            Whether this object is a Scan.
        """
        warn("The `isdsm` property was renamed `is_scan`.", DeprecationWarning, stacklevel=1)
        return True

    def build_tree(self) -> None:
        """Build the Python packages tree."""
        for spec in self.specs:
            if spec.ismodule:
                self.modules.append(Module(spec.name, spec.path, scan=self))
            else:
                self.packages.append(
                    Package(
                        spec.name,
                        spec.path,
                        scan=self,
                        limit_to=spec.limit_to,
                        build_tree=True,
                        build_dependencies=False,
                        enforce_init=self.enforce_init,
                    ),
                )


class Package(RootNode, LeafNode, NodeMixin, PrintMixin):
    """Package class.

    This class represent Python packages as nodes in a tree.
    """

    def __init__(  # noqa: PLR0917
        self,
        name: str,
        path: str,
        scan: Scan | None = None,
        package: Package | None = None,
        limit_to: list[str] | None = None,
        build_tree: bool = True,  # noqa: FBT001,FBT002
        build_dependencies: bool = True,  # noqa: FBT001,FBT002
        enforce_init: bool = True,  # noqa: FBT001,FBT002
        # YORE: Bump 4: Remove block.
        *,
        dsm: Scan | None = _sentinel,  # ty:ignore[invalid-parameter-default]
    ):
        """Initialization method.

        Parameters:
            name: Name of the package.
            path: Path to the package.
            scan: Parent scan.
            package: Parent package.
            limit_to: List of string to limit the recursive tree-building to what is specified.
            build_tree: Auto-build the tree or not.
            build_dependencies: Auto-build the dependencies or not.
            enforce_init: If True, only treat directories if they contain an `__init__.py` file.
            dsm: Deprecated, use `scan`.
        """
        self.name = name
        """Name of the package."""
        self.path = path
        """Path to the package."""
        self.package = package
        """Parent package."""
        self.scan = scan
        """Parent Scan."""
        self.limit_to = limit_to or []
        """List of strings to limit the recursive tree-building."""
        self.enforce_init = enforce_init
        """Whether to enforce the presence of `__init__.py` files."""

        # YORE: Bump 4: Remove block.
        if dsm is not _sentinel:
            warn("The `dsm` parameter was renamed `scan`.", DeprecationWarning, stacklevel=1)
            self.scan = dsm

        RootNode.__init__(self, build_tree)
        LeafNode.__init__(self)

        if build_tree and build_dependencies:
            self.build_dependencies()

    # YORE: Bump 4: Remove block.
    @property
    def dsm(self) -> Scan | None:
        """Deprecated, use `scan`."""
        warn("The `dsm` attribute was renamed `scan`.", DeprecationWarning, stacklevel=1)
        return self.scan

    @property
    def ispackage(self) -> bool:
        """Inherited from NodeMixin. Always True.

        Returns:
            Whether this object is a package.
        """
        return True

    @property
    def issubpackage(self) -> bool:
        """Property to tell if this node is a sub-package.

        Returns:
            This package has a parent.
        """
        return self.package is not None

    @property
    def isroot(self) -> bool:
        """Property to tell if this node is a root node.

        Returns:
            This package has no parent.
        """
        return self.package is None

    def split_limits_heads(self) -> tuple[list[str], list[str]]:
        """Return first parts of dot-separated strings, and rest of strings.

        Returns:
            The heads and rest of the strings.
        """
        heads = []
        new_limit_to = []
        for limit in self.limit_to:
            if "." in limit:
                name, limit = limit.split(".", 1)  # noqa: PLW2901
                heads.append(name)
                new_limit_to.append(limit)
            else:
                heads.append(limit)
        return heads, new_limit_to

    def build_tree(self) -> None:
        """Build the tree for this package."""
        for module in listdir(self.path):  # noqa: PTH208
            abs_m = join(self.path, module)  # noqa: PTH118
            if isfile(abs_m) and module.endswith(".py"):  # noqa: PTH113
                name = splitext(module)[0]  # noqa: PTH122
                if not self.limit_to or name in self.limit_to:
                    self.modules.append(Module(name, abs_m, self.scan, self))
            elif isdir(abs_m) and (isfile(join(abs_m, "__init__.py")) or not self.enforce_init):  # noqa: PTH112, PTH113, PTH118
                heads, new_limit_to = self.split_limits_heads()
                if not heads or module in heads:
                    self.packages.append(
                        Package(
                            module,
                            abs_m,
                            self.scan,
                            self,
                            new_limit_to,
                            build_tree=True,
                            build_dependencies=False,
                            enforce_init=self.enforce_init,
                        ),
                    )

    def cardinal(self, to: Package | Module) -> int:
        """Return the number of dependencies of this package to the given node.

        Parameters:
            to: Target node.

        Returns:
            Number of dependencies.
        """
        return sum(module.cardinal(to) for module in self.submodules)


class Module(LeafNode, NodeMixin, PrintMixin):
    """Module class.

    This class represents a Python module (a Python file).
    """

    RECURSIVE_NODES = (ast.ClassDef, ast.FunctionDef, ast.If, ast.IfExp, ast.Try, ast.With, ast.ExceptHandler)
    """Nodes that can be recursive."""

    def __init__(
        self,
        name: str,
        path: str,
        scan: Scan | None = None,
        package: Package | None = None,
        # YORE: Bump 4: Remove block.
        *,
        dsm: Scan | None = _sentinel,  # ty:ignore[invalid-parameter-default]
    ) -> None:
        """Initialization method.

        Parameters:
            name: Name of the module.
            path: Path to the module.
            scan: Parent scan.
            package: Parent Package.
            dsm: Deprecated, use `scan`.
        """
        super().__init__()
        self.name = name
        """Name of the module."""
        self.path = path
        """Path to the module."""
        self.package = package
        """Package to which the module belongs."""
        self.scan = scan
        """Parent Scan."""
        self.dependencies: list[Dependency] = []
        """List of dependencies."""

        # YORE: Bump 4: Remove block.
        if dsm is not _sentinel:
            warn("The `dsm` parameter was renamed `scan`.", DeprecationWarning, stacklevel=1)
            self.scan = dsm

    # YORE: Bump 4: Remove block.
    @property
    def dsm(self) -> Scan | None:
        """Deprecated, use `scan`."""
        warn("The `dsm` attribute was renamed `scan`.", DeprecationWarning, stacklevel=1)
        return self.scan

    def __contains__(self, item: Package | Module) -> bool:
        """Whether given item is contained inside this module.

        Parameters:
            item (Package/Module): a package or module.

        Returns:
            True if self is item or item is self's package and
                self if an `__init__` module.
        """
        if self is item:
            return True
        return self.package is item and self.name == "__init__"

    @property
    def ismodule(self) -> bool:
        """Inherited from NodeMixin. Always True.

        Returns:
            Whether this object is a module.
        """
        return True

    def as_dict(self, absolute: bool = False) -> dict:  # noqa: FBT001,FBT002
        """Return the dependencies as a dictionary.

        Arguments:
            absolute: Whether to use the absolute name.

        Returns:
            Dictionary of dependencies.
        """
        return {
            "name": self.absolute_name() if absolute else self.name,
            "path": self.path,
            "dependencies": [
                {
                    # 'source': d.source.absolute_name(),  # redundant
                    "target": dep.target if dep.external else dep.target.absolute_name(),  # ty:ignore[missing-union-attribute]
                    "lineno": dep.lineno,
                    "what": dep.what,
                    "external": dep.external,
                }
                for dep in self.dependencies
            ],
        }

    def _to_text(self, **kwargs: Any) -> str:
        indent = kwargs.pop("indent", 2)
        base_indent = kwargs.pop("base_indent", None)
        if base_indent is None:
            base_indent = indent
            indent = 0
        text = [" " * indent + self.name + "\n"]
        new_indent = indent + base_indent
        for dep in self.dependencies:
            external = "! " if dep.external else ""
            text.append(" " * new_indent + external + str(dep) + "\n")
        return "".join(text)

    def _to_csv(self, **kwargs: Any) -> str:
        header = kwargs.pop("header", True)
        text = ["module,path,target,lineno,what,external\n" if header else ""]
        name = self.absolute_name()
        for dep in self.dependencies:
            target = dep.target if dep.external else dep.target.absolute_name()  # ty:ignore[missing-union-attribute]
            text.append(f"{name},{self.path},{target},{dep.lineno},{dep.what or ''},{dep.external}\n")
        return "".join(text)

    def _to_json(self, **kwargs: Any) -> str:
        absolute = kwargs.pop("absolute", False)
        return json.dumps(self.as_dict(absolute=absolute), **kwargs)

    def build_dependencies(self) -> None:
        """Build the dependencies for this module.

        Parse the code with ast, find all the import statements, convert
        them into Dependency objects.
        """
        highest = self.scan or self.root
        for import_ in self.parse_code():
            target = highest.get_target(import_["target"])
            if target:
                what = import_["target"].split(".")[-1]
                if what != target.name:
                    import_["what"] = what
                import_["target"] = target
            self.dependencies.append(Dependency(source=self, **import_))

    def parse_code(self) -> list[dict]:
        """Read the source code and return all the import statements.

        Returns:
            The import statements.
        """
        code = Path(self.path).read_text(encoding="utf-8")
        try:
            body = ast.parse(code).body
        except SyntaxError:
            code = code.encode("utf-8")
            try:
                body = ast.parse(code).body
            except SyntaxError:
                return []
        return self.get_imports(body)

    def get_imports(self, ast_body: Sequence[ast.AST]) -> list[dict]:
        """Return all the import statements given an AST body (AST nodes).

        Parameters:
            ast_body: The body to filter.

        Returns:
            The import statements.
        """
        imports: list[dict] = []
        for node in ast_body:
            if isinstance(node, ast.Import):
                imports.extend({"target": name.name, "lineno": node.lineno} for name in node.names)
            elif isinstance(node, ast.ImportFrom):
                for name in node.names:
                    abs_name = self.absolute_name(self.depth - node.level) + "." if node.level > 0 else ""
                    node_module = node.module + "." if node.module else ""
                    name = abs_name + node_module + name.name  # noqa: PLW2901
                    imports.append({"target": name, "lineno": node.lineno})
            elif isinstance(node, Module.RECURSIVE_NODES):
                imports.extend(self.get_imports(node.body))  # ty:ignore[invalid-argument-type]
                if isinstance(node, ast.Try):
                    imports.extend(self.get_imports(node.finalbody))
        return imports

    def cardinal(self, to: Package | Module) -> int:
        """Return the number of dependencies of this module to the given node.

        Parameters:
            to: The target node.

        Returns:
            Number of dependencies.
        """
        return len([dep for dep in self.dependencies if not dep.external and dep.target in to])  # ty:ignore[unsupported-operator]


class Dependency:
    """Dependency class.

    Represent a dependency from a module to another.
    """

    def __init__(self, source: Module, lineno: int, target: str | Module | Package, what: str | None = None) -> None:
        """Initialization method.

        Parameters:
            source: Source Module.
            lineno: Number of line at which import statement occurs.
            target: The target node.
            what: What is imported (optional).
        """
        self.source = source
        """Source module."""
        self.lineno = lineno
        """Line number of the import statement."""
        self.target = target
        """Target module or package."""
        self.what = what
        """What is imported (optional)."""

    def __str__(self):
        what = f"{self.what or ''} from "
        target = self.target if self.external else self.target.absolute_name()  # ty:ignore[missing-union-attribute]
        return f"{self.source.name} imports {what}{target} (line {self.lineno})"

    @property
    def external(self) -> bool:
        """Property to tell if the dependency's target is a valid node.

        Returns:
            Whether the dependency's target is a valid node.
        """
        return isinstance(self.target, str)
