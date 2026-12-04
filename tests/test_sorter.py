
import pytest
import sorter


@pytest.fixture
def setup_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(sorter, "TARGET_DIR", str(tmp_path))
    return tmp_path


def test_get_unique_path(tmp_path):
    file = tmp_path / "photo.jpg"
    file.touch()

    result = sorter.get_unique_path(str(file))

    assert result == str(tmp_path / "photo_1.jpg")


@pytest.mark.parametrize(
    "filename, folder",
    [
        ("photo.jpg", "Images"),
        ("document.pdf", "Documents"),
        ("archive.zip", "Archives"),
        ("script.py", "Code"),
        ("video.mp4", "Media"),
    ],
)
def test_move_file(setup_dir, filename, folder, monkeypatch):
    monkeypatch.setattr(sorter.time, "sleep", lambda _: None)

    file = setup_dir / filename
    file.write_text("test")

    sorter.move_file(str(file))

    assert (setup_dir / folder / filename).exists()
    assert not file.exists()


def test_unknown_extension(setup_dir, monkeypatch):
    monkeypatch.setattr(sorter.time, "sleep", lambda _: None)

    file = setup_dir / "program.exe"
    file.write_text("test")

    sorter.move_file(str(file))

    assert file.exists()
