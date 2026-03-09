### Description

This .NET enum wraps the `AcTc::CatalogType` ObjectARX enum.

CatalogType enumerates types of tool catalogs.

### Visual Basic

```
Public Enum CatalogTypeFlags
  Catalog = 1
  ShapeCatalog = 4
  StockToolCatalog = 2
End Enum
```

### C#

```
public enum CatalogTypeFlags {
  Catalog = 1,
  ShapeCatalog = 4,
  StockToolCatalog = 2
}
```

### Members

| Members | Description |
| --- | --- |
| Catalog = 1 | Loads the tool catalog. |
| ShapeCatalog = 4 | Loads the shape catalog. |
| StockToolCatalog = 2 | Loads the stock tool catalog. |
