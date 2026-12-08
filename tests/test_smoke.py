from importlib.metadata import version


def test_installed_package_is_importable() -> None:
    import riftbound_analyst

    assert riftbound_analyst.__name__ == "riftbound_analyst"
    assert version("riftbound-analyst")
