### Description

This .NET class wraps the `AcDbHostApplicationServices::ModelerFlavor` ObjectARX enum.

It enumerates the possible levels of geometric modeler support available from the RealDWG host application.

### C#

```
public enum ModelerFlavor {
  Full,
  RegionsOnly,
  ObjectsOnly
}
```

### Visual Basic

```
Public Enum ModelerFlavor
  Full
  RegionsOnly
  ObjectsOnly
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Full | Full modeler support |
| RegionsOnly | Read/view only for all |
| ObjectsOnly | For internal use only |
