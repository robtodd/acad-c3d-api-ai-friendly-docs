### Description

This .NET enum wraps the `AcDb::IndexCreation` ObjectARX enumeration.

This enum supports the INDEXCTL header variable. Fields are bit-coded and can be OR'd together using a bitwise OR.

### C#

```
public enum IndexCreation {
  NoIndex,
  IndexByLayer,
  IndexSpatially
}
```

### Visual Basic

```
Public Enum IndexCreation
  NoIndex
  IndexByLayer
  IndexSpatially
End Enum
```

### Members

| Members | Description |
| --- | --- |
| NoIndex | No layer or spatial indexes are created |
| IndexByLayer | Indexing by Layer is enabled |
| IndexSpatially | Spatial indexing is enabled |
