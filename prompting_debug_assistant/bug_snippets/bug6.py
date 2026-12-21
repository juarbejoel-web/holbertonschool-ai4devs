#!/usr/bin/env python3
"""Build a new task dict, optionally adding tags to it."""


def create_task(title, tags=[]):
    task = {"title": title, "tags": tags}
    return task


def add_tag(task, tag):
    task["tags"].append(tag)
    return task


if __name__ == "__main__":
    t1 = create_task("Write report")
    add_tag(t1, "urgent")

    t2 = create_task("Buy milk")
    print(t1)  # expected {'title': 'Write report', 'tags': ['urgent']}
    print(t2)  # expected {'title': 'Buy milk', 'tags': []}
