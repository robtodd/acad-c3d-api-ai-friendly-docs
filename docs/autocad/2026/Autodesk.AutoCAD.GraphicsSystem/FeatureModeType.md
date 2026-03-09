### Description

This enumeration describes hardware feature configuration mode types.

### C#

```
public enum FeatureModeType {
  kFM_Advanced = 3,
  kFM_Basic = 1,
  kFM_ClassicDx11 = -1,
  kFM_ClassicDx9 = -2,
  kFM_Legacy = -3,
  kFM_Medium = 2,
  kFM_Software = 0,
  kFM_Start = -3,
  kFM_Unknown = 0xffff
}
```

### Visual Basic

```
Public Enum FeatureModeType
  kFM_Advanced = 3
  kFM_Basic = 1
  kFM_ClassicDx11 = -1
  kFM_ClassicDx9 = -2
  kFM_Legacy = -3
  kFM_Medium = 2
  kFM_Software = 0
  kFM_Start = -3
  kFM_Unknown = &Hffff
End Enum
```

### Members

| Members | Description |
| --- | --- |
| kFM\_Advanced = 3 | Advanced mode |
| kFM\_Basic = 1 | Basic mode |
| kFM\_ClassicDx11 = -1 | Classic mode used by DirectX (Dx11) with high quality ('HQ') enabled |
| kFM\_ClassicDx9 = -2 | Classic mode used by DirectX9 (Dx9) |
| kFM\_Legacy = -3 | Legacy mode; High quality ('HQ') is disabled |
| kFM\_Medium = 2 | Medium mode |
| kFM\_Software = 0 | Software mode |
| kFM\_Start = -3 | Legacy mode; high quality ('HQ') is disabled |
| kFM\_Unknown = 0xffff | Unknown |
