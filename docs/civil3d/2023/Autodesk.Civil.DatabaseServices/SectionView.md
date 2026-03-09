Used to display cross sectional data for both existing and finished ground along a sampled cross section line at any given station along a horizontal alignment.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class SectionView : Graph
```

#### Visual Basic

```
Public Class SectionView _
	Inherits Graph
```

#### Visual C++

```
public ref class SectionView : public Graph
```

## Remarks

Section Views depend on a SampleLine, and are views displaying some or all of the Section objects sampled at that sample line.
This graphical view has both abscissa limits based on the length of corresponding sample line and ordinate values based
on the minimum and maximum elevations from the set of sections it is displaying.

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServices.Entity](Entity.md)\
                    [Autodesk.Civil.DatabaseServices.GeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServices.Graph](Graph.md)\
                        Autodesk.Civil.DatabaseServices.SectionView\

## See Also

[SectionView Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/befcb2a9-afcf-88ab-efcb-97df03b3e1b0.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
