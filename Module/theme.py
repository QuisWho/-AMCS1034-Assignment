# Shared visual theme for Laundry Service Assistant
import tkinter as tk
from tkinter import ttk


COLORS = {
    "navy": "#172D4D",
    "blue": "#2563EB",
    "blue_active": "#1D4ED8",
    "background": "#F1F5F9",
    "white": "#FFFFFF",
    "text": "#334155",
    "muted": "#64748B",
    "border": "#CBD5E1",
    "selected": "#DBEAFE",
    "red": "#DC2626",
    "red_active":"#801616"
}


FONTS = {
    "default": ("Segoe UI", 10),
    "button": ("Segoe UI", 10, "bold"),
    "heading": ("Segoe UI", 18, "bold"),
}


def apply_theme(root):
    """Apply the shared ttk theme to a Tkinter root window."""
    # Tk root windows accept bg; ttk.Frame pages use the TFrame style instead.
    try:
        root.configure(bg=COLORS["background"])#为了设置根窗口的背景颜色
    except tk.TclError:#tclerror是tkinter抛出的异常，表示在执行tkinter操作时发生了错误。它通常用于捕获和处理与tkinter相关的错误情况。
        pass

    style = ttk.Style(root)
    style.theme_use("clam")#clam 是一个内置的 ttk 主题，它提供了一种现代化的外观和感觉。

    style.configure(
        "TFrame",#tframe 是 ttk 中的一个小部件，用于创建一个容器框架，可以包含其他小部件。它通常用于组织和布局界面元素。
        background=COLORS["background"]
    )

    
    style.configure(
        "Card.TFrame",#card.tframe 是一个自定义的 ttk 样式，用于创建一个卡片样式的框架。它通常用于显示信息或内容块，具有边框和阴影效果。
        background=COLORS["white"],
        relief='solid',#边框样式
        borderwidth=1,#边框宽度
        padding=15#内部留白
    )

    style.configure(
    "Card.TLabel",#card.tlabel 是一个自定义的 ttk 样式，用于创建一个卡片样式的标签。它通常用于显示文本或标题，具有与 Card.TFrame 一致的外观和感觉。
    background=COLORS["white"],
    foreground=COLORS["text"],
    font=FONTS["default"]
    )

    style.configure(
        "TLabel",#tlabel 是 ttk 中的一个小部件，用于创建一个标签，用于显示文本或图像。它通常用于提供信息或描述界面元素。
        background=COLORS["background"],
        foreground=COLORS["text"],
        font=FONTS["default"]
    )

    style.configure(
        "TButton",#tbutton 是 ttk 中的一个小部件，用于创建一个按钮，用户可以点击它来触发某个操作。它通常用于提交表单、执行命令或导航界面。
        font=FONTS["default"],
        padding=(12, 7),#内部留白
        background=COLORS["white"],
        foreground=COLORS["text"],
        bordercolor=COLORS["border"]
    )
    style.map(
        "TButton",
        background=[("active", "#E2E8F0")],#active 是一个状态，表示按钮处于活动状态，即鼠标悬停在按钮上或按钮被按下时。它通常用于提供视觉反馈，提示用户按钮可以被点击。
        foreground=[("disabled", COLORS["muted"])]#disabled 是一个状态，表示按钮处于禁用状态，即按钮不可点击。它通常用于提供视觉反馈，提示用户按钮当前不可用。
    )

    style.configure(
        "Primary.TButton",#primary.tbutton 是一个自定义的 ttk 样式，用于创建一个主要操作按钮。它通常用于强调某个操作的重要性或优先级，具有与普通按钮不同的外观和感觉。
        font=FONTS["button"],
        padding=(14, 8),
        background=COLORS["blue"],
        foreground=COLORS["white"],
        bordercolor=COLORS["blue"]
    )
    style.map(#map 是一个方法，用于为 ttk 小部件定义不同状态下的样式映射。它允许根据小部件的状态（如活动、禁用、选中等）动态更改小部件的外观和行为。
        "Primary.TButton",
        background=[
            ("pressed", COLORS["blue_active"]),
            ("active", COLORS["blue_active"])
        ],
        foreground=[("disabled", "#CBD5E1")]
    )

    style.configure(
        "TEntry",#tentry 是 ttk 中的一个小部件，用于创建一个文本输入框，用户可以在其中输入和编辑文本。它通常用于表单、搜索栏或其他需要用户输入的场景。
        font=FONTS["default"],
        padding=7,
        fieldbackground=COLORS["white"]#fieldbackground 是一个选项，用于设置 ttk 小部件的字段背景颜色。它通常用于指定输入框、下拉列表或其他可编辑字段的背景颜色，以提供视觉反馈和区分不同的界面元素。
    )

    style.configure(
        "TCombobox",#tcombobox 是 ttk 中的一个小部件，用于创建一个下拉列表框，用户可以从中选择一个选项。它通常用于提供有限的选择范围，节省界面空间。
        font=FONTS["default"],
        padding=5,
        fieldbackground=COLORS["white"]
    )

    style.configure(
        "TCheckbutton",#tcheckbutton 是 ttk 中的一个小部件，用于创建一个复选框，用户可以通过勾选或取消勾选来选择一个或多个选项。它通常用于提供多选功能或启用/禁用某些设置。
        background=COLORS["background"],
        foreground=COLORS["text"],
        font=FONTS["default"]
    )
    style.map(
        "TCheckbutton",
        background=[("active", COLORS["background"])]
    )

    style.configure(
        "Treeview",#treeview 是 ttk 中的一个小部件，用于创建一个树形视图，用户可以在其中查看和操作分层数据。它通常用于显示文件系统、组织结构或其他具有层次关系的数据。
        font=FONTS["default"],
        rowheight=26,#行高
        background=COLORS["white"],
        fieldbackground=COLORS["white"],
        foreground=COLORS["text"]
    )
    style.configure(
        "Treeview.Heading",#treeview.heading 是 ttk 中的一个子样式，用于创建树形视图的表头。它通常用于显示列标题，提供排序功能，并与 Treeview 小部件的外观和感觉保持一致。
        font=FONTS["button"],
        padding=8,
        background="#E2E8F0",
        foreground=COLORS["navy"]
    )
    style.map(
        "Treeview",
        background=[("selected", COLORS["selected"])],
        foreground=[("selected", COLORS["navy"])]
    )
    style.configure(
    "Quick.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=(15, 12),
    background=COLORS["white"],
    foreground=COLORS["blue"],
    bordercolor=COLORS["border"]
    )

    style.configure(
    "Delete.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=(15, 12),
    background=COLORS["red"],
    foreground=COLORS["white"],
    bordercolor=COLORS["red"]
    )
    style.map(
        "Delete.TButton",
        background=[
            ("pressed", COLORS["red_active"]),
            ("active",COLORS["red_active"])
        ],
        foreground=[("disabled", "#CBD5E1")]
           )
