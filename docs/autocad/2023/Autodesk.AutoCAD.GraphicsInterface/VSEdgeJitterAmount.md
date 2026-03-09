### Description

This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeJitterAmount](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeJitterAmount).

It describes the amount of jitter effect to apply to edges.

### Visual Basic

```
Public Enum VSEdgeJitterAmount
  JitterHigh = 3
  JitterLow = 1
  JitterMedium = 2
End Enum
```

### C#

```
public enum VSEdgeJitterAmount {
  JitterHigh = 3,
  JitterLow = 1,
  JitterMedium = 2
}
```

### Members

| Members | Description |
| --- | --- |
| JitterHigh = 3 | A large amount of perturbation will be applied to the edges. |
| JitterLow = 1 | A small amount of perturbation will be applied to the edges. |
| JitterMedium = 2 | A medium amount of perturbation will be applied to the edges. |
