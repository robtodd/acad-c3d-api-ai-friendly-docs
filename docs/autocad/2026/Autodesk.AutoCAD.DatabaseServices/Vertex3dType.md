### Description

This .NET class wraps the `AcDb::Vertex3dType` ObjectARX class.

It lists the type of vertex 3D polylines.

### C#

```
public enum Vertex3dType {
  SimpleVertex,
  ControlVertex,
  FitVertex
}
```

### Visual Basic

```
Public Enum Vertex3dType
  SimpleVertex
  ControlVertex
  FitVertex
End Enum
```

### Members

| Members | Description |
| --- | --- |
| SimpleVertex | A standard vertex within a 3D polyline. |
| ControlVertex | Creates a control point for a polyline. |
| FitVertex | A vertex that was automatically generated as the result of a curve-fit operation. |
