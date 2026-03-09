### Description

This .NET class wraps the `AcDb::DragStat` ObjectARX enum.

It provides status values concerning a drag operation.

### C#

```
public enum DragStatus {
  DragStart,
  DragEnd,
  DragAbort
}
```

### Visual Basic

```
Public Enum DragStatus
  DragStart
  DragEnd
  DragAbort
End Enum
```

### Members

| Members | Description |
| --- | --- |
| DragStart | A drag operation has just started |
| DragEnd | A drag operation has just ended |
| DragAbort | A drag operation has just aborted |
