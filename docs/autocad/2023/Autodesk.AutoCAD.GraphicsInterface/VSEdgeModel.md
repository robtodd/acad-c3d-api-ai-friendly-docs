### Description

This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeModel](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeModel).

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
