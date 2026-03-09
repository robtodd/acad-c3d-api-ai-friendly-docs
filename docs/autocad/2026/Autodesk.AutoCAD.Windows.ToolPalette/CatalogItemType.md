### Description

This .NET class wraps the `CatalogItemType` ObjectARX class. CatalogItemType enumerates types of items that may be found in a tool catalog.

### C#

```
public enum CatalogItemType {
  ItemCatalog = 0x10,
  ItemCategory = 8,
  ItemPackage = 2,
  ItemPalette = 4,
  ItemStockTool = 0x20,
  ItemTool = 1,
  ItemUnknown = 0
}
```

### Visual Basic

```
Public Enum CatalogItemType
  ItemCatalog = &H10
  ItemCategory = 8
  ItemPackage = 2
  ItemPalette = 4
  ItemStockTool = &H20
  ItemTool = 1
  ItemUnknown = 0
End Enum
```

### Members

| Members | Description |
| --- | --- |
| ItemCatalog = 0x10 | Catalog item. |
| ItemCategory = 8 | Category item. |
| ItemPackage = 2 | Package item. |
| ItemPalette = 4 | Palette item. |
| ItemStockTool = 0x20 | Stock tool item. |
| ItemTool = 1 | Tool item. |
| ItemUnknown = 0 | Uninitialized item. |
