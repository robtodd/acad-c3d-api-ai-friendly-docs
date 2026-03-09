### Description

This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::DisplayStyle](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__DisplayStyles).

It describes the combination of enabled display settings.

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

### Members

| Members | Description |
| --- | --- |
| BackgroundsFlag = 1 | Backgrounds are displayed. |
| LightingFlag = 2 | Lighting is displayed. |
| MaterialsFlag = 4 | Materials are displayed. |
| None = 0 | No display settings are enabled. |
| TexturesFlag = 8 | Textures are enabled. |
