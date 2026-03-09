### Description

This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::DisplayStyle](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcGiVisualStyleProperties__DisplayStyles.html).

It describes the combination of enabled display settings.

### C#

```
public enum VSDisplayStyles {
  BackgroundsFlag = 1,
  LightingFlag = 2,
  MaterialsFlag = 4,
  None = 0,
  TexturesFlag = 8
}
```

### Visual Basic

```
Public Enum VSDisplayStyles
  BackgroundsFlag = 1
  LightingFlag = 2
  MaterialsFlag = 4
  None = 0
  TexturesFlag = 8
End Enum
```

### Members

| Members | Description |
| --- | --- |
| BackgroundsFlag = 1 | Backgrounds are displayed. |
| LightingFlag = 2 | Lighting is displayed. |
| MaterialsFlag = 4 | Materials are displayed. |
| None = 0 | No display settings are enabled. |
| TexturesFlag = 8 | Textures are enabled. |
