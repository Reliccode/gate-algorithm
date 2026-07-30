import pytest

from gate.dag import EvaluatorDAG, EvaluatorNode


def test_topological_order_and_ready_nodes() -> None:
    graph = EvaluatorDAG([
        EvaluatorNode("screen", 1.0, 0.8),
        EvaluatorNode("simulate", 5.0, 0.95, dependencies=("screen",)),
        EvaluatorNode("verify", 12.0, 0.99, dependencies=("simulate",)),
    ])
    assert graph.topological_order() == ("screen", "simulate", "verify")
    assert tuple(node.id for node in graph.ready(set())) == ("screen",)
    assert tuple(node.id for node in graph.ready({"screen"})) == ("simulate",)


def test_cycle_is_rejected() -> None:
    with pytest.raises(ValueError, match="cycle"):
        EvaluatorDAG([
            EvaluatorNode("a", 1.0, 1.0, dependencies=("b",)),
            EvaluatorNode("b", 1.0, 1.0, dependencies=("a",)),
        ])
