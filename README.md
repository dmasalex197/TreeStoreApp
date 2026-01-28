# TreeStore

Класс для работы с деревом объектов: хранение плоского списка элементов с полями `id` и `parent` и быстрый доступ к узлам, детям и цепочке родителей.

## Установка и запуск

```bash
# Python 3.10+
python main.py
```

## API

| Метод | Описание |
|-------|----------|
| `get_all()` | Возвращает исходный массив элементов. |
| `get_item(id)` | Возвращает объект элемента по `id` или `None`. |
| `get_children(id)` | Возвращает список дочерних элементов. Пустой список, если детей нет. |
| `get_all_parents(id)` | Возвращает цепочку родителей от прямого родителя до корня (сам элемент не входит). Порядок: от ближайшего родителя к корню. |

Доступ по id и к детям выполняется за O(1) за счёт индексов, построенных при создании хранилища.

## Пример использования

```python
from tree_store import TreeStore
from items import items

ts = TreeStore(items)

# Весь массив
ts.get_all()
# [{"id": 1, "parent": "root"}, {"id": 2, "parent": 1, "type": "test"}, ...]

# Элемент по id
ts.get_item(7)
# {"id": 7, "parent": 4, "type": None}

# Дети узла
ts.get_children(4)
# [{"id": 7, "parent": 4, "type": None}, {"id": 8, "parent": 4, "type": None}]

ts.get_children(5)
# []

# Цепочка родителей (от родителя до корня)
ts.get_all_parents(7)
# [{"id": 4, "parent": 2, "type": "test"}, {"id": 2, "parent": 1, "type": "test"}, {"id": 1, "parent": "root"}]
```

## Формат данных

Каждый элемент — словарь с обязательными полями:

- `id` — уникальный идентификатор;
- `parent` — id родителя или строка `"root"` для корня.

Остальные поля произвольные.

Пример набора данных в `items.py`:

```python
items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]
```

Соответствующее дерево:

```
1 (root)
├── 2
│   ├── 4
│   │   ├── 7
│   │   └── 8
│   ├── 5
│   └── 6
└── 3
```
