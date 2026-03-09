### Description

This .NET enum wraps the `AcDb::SubentType` ObjectARX enum.

An entity can be composed of many graphic subentities, such as arcs, lines, text, vertices, edges, faces, etc. This class creates subentity IDs using one of these subentities and an index. The index is the graphics system marker for the subentity.

### C#

```
public enum SubentityType {
  Null,
  Face,
  Edge,
  Vertex,
  MlineCache,
  Class
}
```

### Visual Basic

```
Public Enum SubentityType
  Null
  Face
  Edge
  Vertex
  MlineCache
  Class
End Enum
```

### Members

| Members | Description |
| --- | --- |
| Null | No subentity. |
| Face | Face subentity, formed when AutoCAD face maps with  to create the associated `Surface`. |
| Edge | Subentities like lines, arcs etc. |
| Vertex | Vertex subentity, formed when AutoCAD vertex maps with  to create the associated `Point3d`. |
| MlineCache | Multiline cache subentity type. |
| Class | The `SubentId.typeClass()` property is non-null and points to the `Class` of the subentity. |
