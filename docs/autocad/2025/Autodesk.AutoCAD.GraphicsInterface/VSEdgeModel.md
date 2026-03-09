### Description

This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeModel](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcGiVisualStyleProperties__EdgeModel.html).

It describes the model to use as a source of edges.

### Visual Basic

```
Public Enum VSEdgeModel
  NoEdges
  Isolines
  FacetEdges
End Enum
```

### C#

```
public enum VSEdgeModel {
  NoEdges,
  Isolines,
  FacetEdges
}
```

### Members

| Members | Description |
| --- | --- |
| NoEdges | No edges will be displayed. |
| Isolines | Display isolines, imaginary lines (edges), which represent the curvature and shape of a drawable. |
| FacetEdges | Display facet edges, the edges between adjoining facets. |
