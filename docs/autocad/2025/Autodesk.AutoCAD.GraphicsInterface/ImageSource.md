### Description

This .NET enum wraps the `AcGiViewportGeometry::ImageSource` ObjectARX enum. It defines where images come from.

### Visual Basic

```
Public Enum ImageSource
  FromDwg
  FromOleObject
  FromRender
End Enum
```

### C#

```
public enum ImageSource {
  FromDwg,
  FromOleObject,
  FromRender
}
```

### Members

| Members | Description |
| --- | --- |
| FromDwg | From Dwg file |
| FromOleObject | From Ole object |
| FromRender | From render image |
