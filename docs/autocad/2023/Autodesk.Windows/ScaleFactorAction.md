### Description

Specifies the action to take when applying a scale factor to a value.

### Visual Basic

```
Public Enum ScaleFactorAction
  Scale
  Restore
End Enum
```

### C#

```
public enum ScaleFactorAction {
  Scale,
  Restore
}
```

### Dynamic-Link Library (DLL)

AdUIMgd.dll

### Members

| Members | Description |
| --- | --- |
| Scale | Scales the value, which is a multiplication operation. |
| Restore | Restores a scaled value back to its original value, which is a division operation. |
