### Description

These values define the content cell types.

**Note:** This .NET class wraps the CellContentType ObjectARX enum.

### C#

```
public enum CellContentTypes {
  Block = 4,
  Field = 2,
  Unknown = 0,
  Value = 1
}
```

### Visual Basic

```
Public Enum CellContentTypes
  Block = 4
  Field = 2
  Unknown = 0
  Value = 1
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Block = 4 | Content is block |
| Field = 2 | Content is field |
| Unknown = 0 | Unknown or invalid content |
| Value = 1 | Content is value in any data type, including text |
