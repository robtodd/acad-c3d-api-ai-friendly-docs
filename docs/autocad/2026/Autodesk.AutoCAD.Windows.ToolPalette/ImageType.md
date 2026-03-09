### Description

This .NET enum wraps the `ImageType` ObjectARX enum.

`ImageType` enumerates the types of image formats that may be contained by `Image` objects.

### C#

```
public enum ImageType {
  Bitmap = 1,
  EnhancedMetaFile = 4,
  Gif = 7,
  Icon = 3,
  Jpeg = 5,
  MetaFile = 2,
  Png = 6,
  Tiff = 8,
  Uninitialized = -1
}
```

### Visual Basic

```
Public Enum ImageType
  Bitmap = 1
  EnhancedMetaFile = 4
  Gif = 7
  Icon = 3
  Jpeg = 5
  MetaFile = 2
  Png = 6
  Tiff = 8
  Uninitialized = -1
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Bitmap = 1 | Bitmap image. |
| EnhancedMetaFile = 4 | Enhanced meta file image. |
| Gif = 7 | Gif image. |
| Icon = 3 | Icon image. |
| Jpeg = 5 | Jpeg image. |
| MetaFile = 2 | Metafile image. |
| Png = 6 | Png image. |
| Tiff = 8 | Tiff image. |
| Uninitialized = -1 | `Image` object not loaded. |
