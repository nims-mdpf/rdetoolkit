"""The CLI's lazy ``workflows`` proxy stays patchable under pytest 9.2.

pytest 9.2.0 undoes ``monkeypatch.setattr`` by consulting ``target.__dict__``;
a proxy whose names resolve through ``__getattr__`` made the undo call
``delattr`` on the proxy, which raised, so the stub installed by
``tests/cmd/test_run.py::stub_workflow_run`` stayed on ``rdetoolkit.workflows``
and later tests ran against it.

Ported from the v2 line (PR #557).

| ID | Kind | Scenario | Expected |
|----|------|----------|----------|
| TC-EP-PROXY-001 | EP | ``vars(cli.workflows)`` | the real module's namespace (``run`` present, same object) |
| TC-EP-PROXY-002 | EP | monkeypatch ``run`` through the proxy, then undo | stub visible on both during; original restored after |
| TC-BV-PROXY-001 | BV | proxy private state | ``_module_name`` still readable, forwarding unchanged |
"""

from __future__ import annotations

import pytest

import rdetoolkit.cli as cli_module
import rdetoolkit.workflows as workflows_module


def test_proxy_namespace_is_the_module_namespace__tc_ep_proxy_001() -> None:
    """TC-EP-PROXY-001: ``vars()`` of the proxy is the module's namespace."""
    # Given: the lazy proxy the CLI exposes for rdetoolkit.workflows
    # When: reading its namespace
    namespace = vars(cli_module.workflows)

    # Then: it is the real module's namespace
    assert namespace["run"] is workflows_module.run
    assert namespace is vars(workflows_module)


def test_monkeypatch_through_the_proxy_is_undone__tc_ep_proxy_002() -> None:
    """TC-EP-PROXY-002: a stub set through the proxy is removed when the patch is undone."""
    # Given: the original workflows.run
    original = workflows_module.run

    def _stub(**_: object) -> str:
        return "stub"

    # When: patching run through the proxy and leaving the context
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(cli_module.workflows, "run", _stub)
        assert cli_module.workflows.run is _stub
        assert workflows_module.run is _stub

    # Then: the original function is back on both the module and the proxy
    assert workflows_module.run is original
    assert cli_module.workflows.run is original


def test_proxy_private_state_still_works__tc_bv_proxy_001() -> None:
    """TC-BV-PROXY-001: the proxy's own fields and forwarding are unchanged."""
    # Given: the lazy proxy
    proxy = cli_module.workflows

    # Then: its private field, repr and attribute forwarding still work
    assert proxy._module_name == "rdetoolkit.workflows"  # noqa: SLF001
    assert repr(proxy) == "<LazyModuleProxy rdetoolkit.workflows>"
    assert proxy.run is workflows_module.run
