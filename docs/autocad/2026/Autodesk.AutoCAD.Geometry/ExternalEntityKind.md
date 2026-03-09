### Description

This .NET enum wraps the `AcGe::ExternalEntityKind` ObjectARX enum. This defines the type of external entity that can be accessed through GeLib interface.

### C#

```
public enum ExternalEntityKind {
  AcisEntity,
  ExternalEntityUndefined
}
```

### Visual Basic

```
Public Enum ExternalEntityKind
  AcisEntity
  ExternalEntityUndefined
End Enum
```

### Members

| Members | Description |
| --- | --- |
| AcisEntity | ACIS entities from the file generated in ASCII ACIS SAT format. |
| ExternalEntityUndefined | Undefined external entity. |
