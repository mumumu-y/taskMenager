import unittest
from unittest.mock import patch
from main import add_task, delete_task, mark_done

class TestTaskManager(unittest.TestCase):

    @patch('builtins.input', side_effect=['Купить хлеб'])
    def test_add_task_success(self, mock_input):
        tasks = []
        add_task(tasks)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]['title'], 'Купить хлеб')

    @patch('builtins.input', side_effect=['1'])
    def test_delete_task_success(self, mock_input):
        tasks = [{'title': 'Задача', 'done': False}]
        delete_task(tasks)
        self.assertEqual(len(tasks), 0)

    @patch('builtins.input', side_effect=['1'])
    def test_mark_done_success(self, mock_input):
        tasks = [{'title': 'Задача', 'done': False}]
        mark_done(tasks)
        self.assertTrue(tasks[0]['done'])

    @patch('builtins.input', side_effect=['99'])
    def test_delete_task_invalid_index(self, mock_input):
        tasks = [{'title': 'Задача', 'done': False}]
        delete_task(tasks)
        self.assertEqual(len(tasks), 1)

    @patch('builtins.input', side_effect=['а'])
    def test_delete_task_invalid_input(self, mock_input):
        tasks = [{'title': 'Задача', 'done': False}]
        delete_task(tasks)
        self.assertEqual(len(tasks), 1)

if __name__ == '__main__':
    unittest.main()