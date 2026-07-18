class Backpack:

    def __init__(self):
        self._item = []

    @property
    def items(self):
        return self._items
    
    def add_item(self, item):
        if isinstance(item, str):
            self._item.append(item)
        else:
            print('Please provide a valid item')

    def remove_item(self, item):
        if item in self._items:
            self._items.remove(items)
            return 1
        else:
            return 0
        
    def has_item(self, item):
        # Regresa verdedero o falso si esta o no
        return item in self._items
