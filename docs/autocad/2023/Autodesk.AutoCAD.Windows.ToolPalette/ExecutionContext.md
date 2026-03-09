### Description

This .NET class wraps the `ExecutionContext` ObjectARX class. `ExecutionContext` contains values that indicate how a Tool Palette tool is launched.

### Visual Basic

```
Public Enum ExecutionContext
  LeftButtonClicked
  DroppedInDrawing
End Enum
```

### C#

```
public enum ExecutionContext {
  LeftButtonClicked,
  DroppedInDrawing
}
```

### Members

| Members | Description |
| --- | --- |
| LeftButtonClicked | Left mouse button clicked to execute the tool. |
| DroppedInDrawing | Tool dropped into the drawing window. |
