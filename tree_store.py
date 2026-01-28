class TreeStore:
    def __init__(self, items: list):
        self.items: list = items
        self.items_by_id: dict = {item["id"]: item for item in items}
        self.children_by_parent_id: dict = {}

        for item in items:
            parent_id = item.get("parent")
            if parent_id not in self.children_by_parent_id:
                self.children_by_parent_id[parent_id] = []
            self.children_by_parent_id[parent_id].append(item)

    def get_all(self) -> list:
        """Возвращает изначальный массив элементов"""
        return self.items

    def get_item(self, id_: int) -> dict | None:
        """Принимает id элемента и возвращает сам объект элемента"""
        return self.items_by_id.get(id_)

    def get_children(self, id_: int) -> list:
        """
        Принимает id элемента и возвращает массив элементов,
        являющихся дочерними для того элемента, чей id получен в аргументе.
        Если у элемента нет дочерних, то возвращается пустой массив.
        """
        return self.children_by_parent_id.get(id_, [])

    def get_all_parents(self, id_: int) -> list:
        """
        Принимает id элемента и возвращает массив из цепочки родительских элементов,
        начиная от самого элемента, чей id был передан в аргументе и до корневого элемента.
        Сохраняется порядок элементов.
        """
        result = []
        item = self.items_by_id.get(id_)

        while item:
            result.append(item)
            if item["parent"] == "root":
                break
            item = self.items_by_id.get(item["parent"])

        return result
