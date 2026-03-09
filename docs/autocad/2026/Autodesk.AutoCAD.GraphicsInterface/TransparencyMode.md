### Description

This enum defines the transparency mode to display the image with.

### C#

```
public enum TransparencyMode {
  TransparencyOff,
  Transparency1Bit,
  Transparency8Bit
}
```

### Visual Basic

```
Public Enum TransparencyMode
  TransparencyOff
  Transparency1Bit
  Transparency8Bit
End Enum
```

### Members

| Members | Description |
| --- | --- |
| TransparencyOff | Pixel alpha ignored, all pixels are opaque |
| Transparency1Bit | Pixel alpha determines transparency on/off, with 0 being completely transparent, and 1 to 255 completely opaque |
| Transparency8Bit | Pixel alpha determines transparency level, from 0 (completely transparent) to 255 (completely opaque) |
