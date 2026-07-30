from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class EvaluatorNode:
    id: str
    estimated_cost: float
    reliability: float
    dependencies: tuple[str, ...] = ()
    metadata: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.estimated_cost <= 0:
            raise ValueError("estimated_cost must be positive")
        if not 0.0 <= self.reliability <= 1.0:
            raise ValueError("reliability must be between 0 and 1")
        if self.id in self.dependencies:
            raise ValueError("an evaluator cannot depend on itself")


class EvaluatorDAG:
    def __init__(self, nodes: tuple[EvaluatorNode, ...] | list[EvaluatorNode]) -> None:
        self._nodes = {node.id: node for node in nodes}
        if len(self._nodes) != len(nodes):
            raise ValueError("evaluator ids must be unique")
        self._validate_dependencies()
        self._order = self._topological_sort()

    @property
    def nodes(self) -> Mapping[str, EvaluatorNode]:
        return dict(self._nodes)

    def topological_order(self) -> tuple[str, ...]:
        return self._order

    def ready(self, completed: set[str]) -> tuple[EvaluatorNode, ...]:
        return tuple(
            self._nodes[node_id]
            for node_id in self._order
            if node_id not in completed
            and set(self._nodes[node_id].dependencies).issubset(completed)
        )

    def _validate_dependencies(self) -> None:
        missing = {
            dependency
            for node in self._nodes.values()
            for dependency in node.dependencies
            if dependency not in self._nodes
        }
        if missing:
            raise ValueError(f"unknown evaluator dependencies: {sorted(missing)}")

    def _topological_sort(self) -> tuple[str, ...]:
        indegree = {node_id: 0 for node_id in self._nodes}
        children: dict[str, list[str]] = {node_id: [] for node_id in self._nodes}
        for node in self._nodes.values():
            for dependency in node.dependencies:
                indegree[node.id] += 1
                children[dependency].append(node.id)

        queue = sorted(node_id for node_id, degree in indegree.items() if degree == 0)
        order: list[str] = []
        while queue:
            current = queue.pop(0)
            order.append(current)
            for child in sorted(children[current]):
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)
                    queue.sort()

        if len(order) != len(self._nodes):
            raise ValueError("evaluator graph contains a cycle")
        return tuple(order)
