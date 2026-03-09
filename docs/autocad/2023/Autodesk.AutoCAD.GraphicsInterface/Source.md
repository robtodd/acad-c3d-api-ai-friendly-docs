### Description

This .NET class wraps the `AcGiMaterialMap::Source` ObjectARX class. This enumeration provides values that describe the source of an `MaterialMap` object's image data.

### Visual Basic

```
Public Enum Source
  Scene
  File
  Procedural
End Enum
```

### C#

```
public enum Source {
  Scene,
  File,
  Procedural
}
```

### Members

| Members | Description |
| --- | --- |
| Scene | Image data is generated from the current scene. |
| File | Image data is from a file. |
| Procedural | Image data is from a procedural. |
