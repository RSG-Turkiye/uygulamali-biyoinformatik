import os
import pytest
from rsg_check.loader import load_assignment

SELECTED = os.environ.get("RSG_CHECK_ASSIGNMENTS", "").split(",")
ROOT = os.environ.get("RSG_CHECK_PARTICIPANT_DIR")


def pytest_collection_modifyitems(config, items):
    if not SELECTED or not ROOT:
        return
    for item in items:
        if not any(name in item.nodeid for name in SELECTED):
            item.add_marker(pytest.mark.skip(reason="Bu çalıştırmada seçilmedi"))


@pytest.fixture
def function(request):
    assignment = request.node.get_closest_marker("assignment").args[0]
    try:
        return load_assignment(ROOT, assignment)
    except FileNotFoundError as exc:
        pytest.fail(str(exc))
    except AttributeError as exc:
        pytest.fail(str(exc))
    except Exception as exc:
        pytest.fail(f"Ödev dosyası yüklenirken hata oluştu: {type(exc).__name__}: {exc}")
