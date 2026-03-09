### Description

A delegate implemented by observers that are interested in validating child item events.

### Visual Basic

```
Public Delegate Sub IsChildValidHandler(UIElement child) As bool
```

### C#

```
public delegate bool IsChildValidHandler(UIElement child);
```

### Parameters

| Parameters | Description |
| --- | --- |
| child | Input UI element to validate |

### Returns

`True` if the UI element is valid, else `False`.
