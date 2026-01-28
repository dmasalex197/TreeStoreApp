from tree_store import TreeStore
from items import items

if __name__ == "__main__":
    ts = TreeStore(items)
    ts.get_all()
    ts.get_item(7)
    ts.get_children(4)
    ts.get_children(5)
    p = ts.get_all_parents(7)
    print(p)

    # [
    #   {"id": 4, "parent": 2, "type": "test"},
    #   {"id": 2, "parent": 1, "type": "test"},
    #   {"id": 1, "parent": "root"}
    #   ]
