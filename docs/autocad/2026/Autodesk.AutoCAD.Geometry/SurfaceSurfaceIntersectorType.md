### Description

This .NET enum wraps the `AcGe::ssiType` ObjectARX enum. These values categorize the surface/surface intersection component.

### C#

```
public enum SurfaceSurfaceIntersectorType {
  Transverse,
  Tangent,
  AntiTangent
}
```

### Visual Basic

```
Public Enum SurfaceSurfaceIntersectorType
  Transverse
  Tangent
  AntiTangent
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Transverse | Non-tangent intersection. |
| Tangent | Tangent intersection. Surface normals identical at any point within the component. |
| AntiTangent | Tangent intersection. Surface normals opposite at any point within the component. |
