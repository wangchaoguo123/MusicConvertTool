import pytest
import tkinter as tk
from tkinter import ttk
from src.views.main_view import MainView
from src.views.file_list_view import FileListView
from src.views.parameter_view import ParameterView
from src.views.progress_view import ProgressView


def test_main_view_creation():
    root = tk.Tk()
    view = MainView(root)
    assert view.root == root
    assert view.root.title() == "音乐格式转换器"
    root.destroy()


def test_file_list_view_creation():
    root = tk.Tk()
    frame = ttk.Frame(root)
    view = FileListView(frame)
    assert view.frame == frame
    root.destroy()


def test_parameter_view_creation():
    root = tk.Tk()
    frame = ttk.Frame(root)
    view = ParameterView(frame)
    assert view.frame == frame
    root.destroy()


def test_progress_view_creation():
    root = tk.Tk()
    frame = ttk.Frame(root)
    view = ProgressView(frame)
    assert view.frame == frame
    root.destroy()