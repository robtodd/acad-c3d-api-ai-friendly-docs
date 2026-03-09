### Description

This enum defines view update flags, providing context to the view update reactor methods.

### Visual Basic

```
Public Enum ViewUpdateFlags
  CameraChanged = 1
End Enum
```

### C#

```
public enum ViewUpdateFlags {
  CameraChanged = 1
}
```

### Members

| Members | Description |
| --- | --- |
| CameraChanged = 1 | Indicates that the view was or will be updated due to a camera change (position, twist angle, zoom lens, etc.). |

### See Also

Autodesk.AutoCAD.GraphicsSystem.ViewUpdateEventArgs
