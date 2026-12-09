from switchlog import paths


def test_override_wins(tmp_path, monkeypatch):
    monkeypatch.setenv("SWITCHLOG_DATA_DIR", str(tmp_path / "o"))
    monkeypatch.setenv("SNAP_USER_COMMON", str(tmp_path / "s"))
    assert paths.data_dir() == tmp_path / "o"


def test_snap_uses_common(tmp_path, monkeypatch):
    monkeypatch.delenv("SWITCHLOG_DATA_DIR", raising=False)
    monkeypatch.setenv("SNAP_USER_COMMON", str(tmp_path / "s"))
    assert paths.data_dir() == tmp_path / "s"


def test_default_uses_platformdirs(tmp_path, monkeypatch):
    monkeypatch.delenv("SWITCHLOG_DATA_DIR", raising=False)
    monkeypatch.delenv("SNAP_USER_COMMON", raising=False)
    monkeypatch.setattr(paths, "user_data_dir", lambda app: str(tmp_path / app))
    assert paths.data_dir() == tmp_path / "switchlog"
