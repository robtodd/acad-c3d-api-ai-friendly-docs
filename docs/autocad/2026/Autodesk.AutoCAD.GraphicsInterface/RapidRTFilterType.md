### Description

Filter Type.

The enumeration to specify the filter types.

### C#

```
public enum RapidRTFilterType {
  Box,
  Triangle,
  Gaussian,
  Lanczos,
  Mitchell
}
```

### Visual Basic

```
Public Enum RapidRTFilterType
  Box
  Triangle
  Gaussian
  Lanczos
  Mitchell
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Box | Box filter type. Default size is 1.0, which is also the recommended value. |
| Triangle | Triangle filter type Default size: 2.0 |
| Gaussian | Gaussian filter type Default size: 3.0, which is also the recommended value. |
| Lanczos | Lanczos filter type Default size: 4.0 |
| Mitchell | Mitchell filter type Default size: 4.0 |
