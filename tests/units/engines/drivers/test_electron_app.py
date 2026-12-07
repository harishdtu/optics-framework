import asyncio
from types import SimpleNamespace

import pytest

from optics_framework.common.error import Code, OpticsError
from optics_framework.engines.drivers.electron_app import ElectronApp


def test_evaluate_reports_a_closed_app_as_a_dead_session():
    app = ElectronApp.__new__(ElectronApp)
    app._process = SimpleNamespace(poll=lambda: 0)
    app._log_tail = lambda: "app log"
    app._find_inspector = lambda: "ws://127.0.0.1:1/devtools"

    with pytest.raises(OpticsError) as caught:
        asyncio.run(app.evaluate("1 + 1"))

    assert caught.value.code == Code.E0106
    assert "exited with code 0" in caught.value.message
    assert "app log" in caught.value.message
