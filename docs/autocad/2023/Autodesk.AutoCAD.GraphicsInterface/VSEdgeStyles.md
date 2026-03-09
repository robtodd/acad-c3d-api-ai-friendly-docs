### Description

This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::EdgeStyle](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeStyles).

It describes the combination of edge styles to display.

### Visual Basic

```
Public Enum VSEdgeStyles
  IntersectionFlag = 8
  None = 0
  ObscuredFlag = 4
  SilhouetteFlag = 2
  VisibleFlag = 1
End Enum
```

### C#

```
public enum VSEdgeStyles {
  IntersectionFlag = 8,
  None = 0,
  ObscuredFlag = 4,
  SilhouetteFlag = 2,
  VisibleFlag = 1
}
```

### Members

| Members | Description |
| --- | --- |
| IntersectionFlag = 8 | Intersection edges will be displayed. An intersection edges is that which is inferred from portions of different intersecting objects. |
| None = 0 | No styles will be applied to the edges. |
| ObscuredFlag = 4 | Obscured edges will be displayed. An obscured edge is that which would not be normally be visible when in a shaded view. |
| SilhouetteFlag = 2 | Silhouette edges will be displayed. A silhouette edge is an edge connecting a back facing polygon with a front facing polygon. |
| VisibleFlag = 1 | Visible edges will be displayed. |
