### Description

This enum lists possible return status values for tool palette context menus.

### C#

```
public enum ReturnStatus {
  ContextMenuShow,
  ContextMenuHide,
  ExecutionCanceled,
  ExecutionCancelRejected,
  ContextMenuUpdatePalette
}
```

### Visual Basic

```
Public Enum ReturnStatus
  ContextMenuShow
  ContextMenuHide
  ExecutionCanceled
  ExecutionCancelRejected
  ContextMenuUpdatePalette
End Enum
```

### Members

| Members | Description |
| --- | --- |
| ContextMenuShow | Shows tool palette context menu. |
| ContextMenuHide | Hides tool palette context menu. |
| ExecutionCanceled | Cancels execution of tool palette context menu operation. |
| ExecutionCancelRejected | Rejects execution of tool palette context menu cancel operation. |
| ContextMenuUpdatePalette | Updates tool palette context menu. |
