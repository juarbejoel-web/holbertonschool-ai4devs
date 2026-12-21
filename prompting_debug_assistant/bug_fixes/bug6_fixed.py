#!/usr/bin/env python3
"""Build a new task dict, optionally adding tags to it."""


def create_task(title, tags=None):
    # None sentinel: a fresh list per call. list() also copies the
    # caller's list so add_tag() can't modify it behind their back.
    task = {"title": title, "tags": list(tags) if tags is not None else []}
    return task


def add_tag(task, tag):
    task["tags"].append(tag)
    return task


if __name__ == "__main__":
    t1 = create_task("Write report")
    add_tag(t1, "urgent")
    t2 = create_task("Buy milk")
    assert t1 == {"title": "Write report", "tags": ["urgent"]}
    assert t2 == {"title": "Buy milk", "tags": []}
    print(t1, "OK")
    print(t2, "OK")

    shared = ["home"]
    t3 = create_task("Clean", shared)
    add_tag(t3, "weekend")
    assert shared == ["home"], shared
    assert t3["tags"] == ["home", "weekend"]
    print(t3, "| caller list untouched:", shared, "OK")
