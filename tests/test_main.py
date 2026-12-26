"""Tests for the StudySprint application."""

import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import mock_open, patch

from src.studysprint import main


class TestStudySprint(unittest.TestCase):

    # load_tasks() tests

    def test_missing_file_returns_empty_list(self):
        with patch("builtins.open", side_effect=FileNotFoundError):
            self.assertEqual(main.load_tasks(), [])

    def test_empty_file_returns_empty_list(self):
        with patch("builtins.open", mock_open(read_data="")):
            self.assertEqual(main.load_tasks(), [])

    def test_valid_json_returns_tasks(self):
        sample_tasks = [
            {
                "id": 1,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            }
        ]

        json_data = (
            '[{"id": 1, "title": "Study Python", '
            '"subject": "Programming", '
            '"completed": false}]'
        )

        with patch("builtins.open", mock_open(read_data=json_data)):
            self.assertEqual(main.load_tasks(), sample_tasks)

    def test_legacy_tasks_receive_ids(self):
        json_data = (
            '[{"title": "Study Python", '
            '"subject": "Programming", '
            '"completed": false}]'
        )

        with patch("builtins.open", mock_open(read_data=json_data)):
            loaded_tasks = main.load_tasks()

        self.assertEqual(loaded_tasks[0]["id"], 1)

    def test_invalid_json_stops_application(self):
        invalid_json = '{"title": "Study Python"'

        with patch("builtins.open", mock_open(read_data=invalid_json)):
            with self.assertRaises(SystemExit) as error:
                main.load_tasks()

        self.assertIn("invalid JSON", str(error.exception))

    # add_task() tests

    def test_add_task_saves_valid_task(self):
        with patch.object(main, "tasks", []) as test_tasks:
            with patch(
                "builtins.input",
                side_effect=["Study Python", "Programming"]
            ):
                with patch.object(main, "save_tasks") as mock_save:
                    main.add_task()

        expected_task = {
            "id": 1,
            "title": "Study Python",
            "subject": "Programming",
            "completed": False
        }

        self.assertEqual(test_tasks, [expected_task])
        mock_save.assert_called_once_with([expected_task])

    def test_add_task_rejects_empty_title(self):
        with patch.object(main, "tasks", []) as test_tasks:
            with patch(
                "builtins.input",
                side_effect=["", "Programming"]
            ):
                with patch.object(main, "save_tasks") as mock_save:
                    main.add_task()

        self.assertEqual(test_tasks, [])
        mock_save.assert_not_called()

    def test_add_task_rejects_empty_subject(self):
        with patch.object(main, "tasks", []) as test_tasks:
            with patch(
                "builtins.input",
                side_effect=["Study Python", ""]
            ):
                with patch.object(main, "save_tasks") as mock_save:
                    main.add_task()

        self.assertEqual(test_tasks, [])
        mock_save.assert_not_called()

    # complete_task() tests

    def test_complete_task_marks_task_completed(self):
        sample_tasks = [
            {
                "id": 3,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            }
        ]

        with patch.object(main, "tasks", sample_tasks):
            with patch("builtins.input", return_value="3"):
                with patch.object(main, "save_tasks") as mock_save:
                    main.complete_task()

        self.assertTrue(sample_tasks[0]["completed"])
        mock_save.assert_called_once_with(sample_tasks)

    def test_complete_task_rejects_invalid_id(self):
        sample_tasks = [
            {
                "id": 4,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            }
        ]

        with patch.object(main, "tasks", sample_tasks):
            with patch("builtins.input", return_value="99"):
                with patch.object(main, "save_tasks") as mock_save:
                    main.complete_task()

        self.assertFalse(sample_tasks[0]["completed"])
        mock_save.assert_not_called()

    def test_complete_task_rejects_non_numeric_input(self):
        sample_tasks = [
            {
                "id": 6,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            }
        ]

        with patch.object(main, "tasks", sample_tasks):
            with patch("builtins.input", return_value="abc"):
                with patch.object(main, "save_tasks") as mock_save:
                    main.complete_task()

        self.assertFalse(sample_tasks[0]["completed"])
        mock_save.assert_not_called()

    def test_complete_task_rejects_already_completed_task(self):
        sample_tasks = [
            {
                "id": 7,
                "title": "Study Python",
                "subject": "Programming",
                "completed": True
            }
        ]

        with patch.object(main, "tasks", sample_tasks):
            with patch("builtins.input", return_value="7"):
                with patch.object(main, "save_tasks") as mock_save:
                    main.complete_task()

        self.assertTrue(sample_tasks[0]["completed"])
        mock_save.assert_not_called()

    def test_complete_task_with_empty_list(self):
        with patch.object(main, "tasks", []):
            with patch("builtins.input") as mock_input:
                with patch.object(main, "save_tasks") as mock_save:
                    main.complete_task()

        mock_input.assert_not_called()
        mock_save.assert_not_called()

    # view_tasks() tests

    def test_view_tasks_with_empty_list(self):
        output = StringIO()

        with patch.object(main, "tasks", []):
            with redirect_stdout(output):
                main.view_tasks()

        self.assertIn("No tasks available yet.", output.getvalue())

    def test_view_tasks_displays_task_details(self):
        sample_tasks = [
            {
                "id": 8,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            },
            {
                "id": 9,
                "title": "Revise SQL",
                "subject": "Database",
                "completed": True
            }
        ]

        output = StringIO()

        with patch.object(main, "tasks", sample_tasks):
            with redirect_stdout(output):
                main.view_tasks()

        displayed_output = output.getvalue()

        self.assertIn("ID: 8", displayed_output)
        self.assertIn("Study Python", displayed_output)
        self.assertIn("Programming", displayed_output)
        self.assertIn("Pending", displayed_output)
        self.assertIn("ID: 9", displayed_output)
        self.assertIn("Revise SQL", displayed_output)
        self.assertIn("Database", displayed_output)
        self.assertIn("Completed", displayed_output)

    # save_tasks() tests

    def test_save_tasks_writes_valid_json(self):
        sample_tasks = [
            {
                "id": 9,
                "title": "Study Python",
                "subject": "Programming",
                "completed": False
            }
        ]

        with patch("builtins.open", mock_open()) as mocked_file:
            main.save_tasks(sample_tasks)

        mocked_file.assert_called_once_with("data/tasks.json", "w")

        written_content = "".join(
            call.args[0]
            for call in mocked_file().write.call_args_list
        )

        self.assertEqual(json.loads(written_content), sample_tasks)


if __name__ == "__main__":
    unittest.main()
