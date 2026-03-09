### Description

This .NET class wraps the `AcGridProp` ObjectARX struct, which stores grid line properties..

### Visual Basic

```
Public Structure GridPropertyParameter
  Public PropertyMask As GridProperties
  Public LineStyle As Autodesk.AutoCAD.DatabaseServices.GridLineStyle
  Public LineWeight As Autodesk.AutoCAD.DatabaseServices.LineWeight
  Public Linetype As ObjectId
  Public Color As Autodesk.AutoCAD.Colors.Color
  Public Visibility As Autodesk.AutoCAD.DatabaseServices.Visibility
  Public DoubleLineSpacing As double
End Structure
```

### C#

```
public struct GridPropertyParameter {
  public GridProperties PropertyMask;
  public Autodesk.AutoCAD.DatabaseServices.GridLineStyle LineStyle;
  public Autodesk.AutoCAD.DatabaseServices.LineWeight LineWeight;
  public ObjectId Linetype;
  public Autodesk.AutoCAD.Colors.Color Color;
  public Autodesk.AutoCAD.DatabaseServices.Visibility Visibility;
  public double DoubleLineSpacing;
}
```

### Members

| Members | Description |
| --- | --- |
| public GridProperties PropertyMask; | Mask to specify the grid properties to get or set. The properties should be combined using OR. |
| public Autodesk.AutoCAD.DatabaseServices.GridLineStyle LineStyle; | Grid line style |
| public Autodesk.AutoCAD.DatabaseServices.LineWeight LineWeight; | Grid line weight |
| public ObjectId Linetype; | Grid line type |
| public Autodesk.AutoCAD.Colors.Color Color; | Grid line color |
| public Autodesk.AutoCAD.DatabaseServices.Visibility Visibility; | Grid line visibility |
| public double DoubleLineSpacing; | Grid line double line spacing used if grid has double line style. |
