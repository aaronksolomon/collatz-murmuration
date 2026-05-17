import json

from collatz.coll_utils import save_list_to_file, save_to_json_file


def test_file_helpers_write_text_and_json(tmp_path) -> None:
    list_path = tmp_path / "values.txt"
    json_path = tmp_path / "values.json"

    save_list_to_file([1, "two", 3], list_path)
    save_to_json_file({"values": [1, 2, 3]}, json_path)

    assert list_path.read_text() == "1\ntwo\n3\n"
    assert json.loads(json_path.read_text()) == {"values": [1, 2, 3]}
