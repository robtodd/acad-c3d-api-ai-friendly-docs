### Description

Image option flags.

### Visual Basic

```
Public Enum ImageOptionFlags
  None
  RenderBitmapOpaque
  UserOverride
End Enum
```

### C#

```
public enum ImageOptionFlags {
  None,
  RenderBitmapOpaque,
  UserOverride
}
```

### Members

| Members | Description |
| --- | --- |
| None | No image option. |
| RenderBitmapOpaque | Renders bitmap images opaque. Without this option bitmap images are rendered transparently by taking the pixel color at 0,0 as the transparent color |
| UserOverride | Enables user override of image option. If this flag is set the tool will no longer auto-generate the image. |
